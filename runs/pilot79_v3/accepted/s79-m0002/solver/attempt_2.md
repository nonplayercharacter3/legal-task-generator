# MEMORANDUM

**TO:** [Partner]
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Broukond / Novisk Stock Purchase — Issue Identification and Recommended Fixes

---

## Summary

I reviewed all six documents in the matter folder. I have identified **seven issues** that require attention before we go back to Novisk. Two are critical and should be raised immediately; the remaining five range from high to moderate priority.

---

## Issue 1 — IP Representations Carve-Out Does Not Match What the Board Was Told

**Where:**
- Board Consent, § 1.2.2 (page 2)
- SPA, § 9.5(b) (page 9)
- SPA, § 1.1, definition of "IP Representations" (page 1)
- IP Assignment Agreement, § 6.4 (page 3)

**The problem:**

Board Consent § 1.2.2 states:

> "The Board approves the transaction on the understanding, confirmed by management and transaction counsel, that Novisk's liability for breach of the Section 4.12 IP representations will not be subject to the Cap. Those representations cover non-infringement, sufficiency of Intellectual Property and protection of trade secrets."

However, SPA § 9.5(b) carves out from the Cap only "breach of any IP Representation." The term "IP Representations" is defined in SPA § 1.1 as having "the meaning set forth in the IP Assignment Agreement." In the IP Assignment Agreement, § 6.4 defines "IP Representations" as "the representations and warranties of Assignor set forth in Section 6.1" — i.e., Title, Registration and Status, Maintenance, Inventor Assignments, No Licenses or Conflicting Grants, Proceedings, and Government Rights.

Section 4.12 of the SPA (non-infringement, IP sufficiency, trade secret protection, employee/contractor assignments for Company IP) is a **separate set of representations** made by Seller in the SPA. It is **not** an "IP Representation" as defined. A breach of SPA § 4.12 is therefore subject to the $21.4M Cap and the $1.605M Deductible.

**Why it matters for Broukond:**

The Board approved a $214M acquisition on the express understanding that the core IP reps (non-infringement, sufficiency, trade secrets) are uncapped. In reality, only the narrower IP Assignment Agreement § 6.1 reps (title, maintenance, no conflicting grants, etc.) are uncapped. If, for example, the coating line infringes a third-party patent (SPA § 4.12(b)) or the IP is insufficient to run the business post-Closing (SPA § 4.12(d)), Broukond's recovery is capped at $21.4M and subject to the $1.605M deductible — not the unlimited exposure the Board was led to believe.

**Recommended fix:**

Amend SPA § 9.5(b) to add "breach of Section 4.12" to the list of carve-outs from the Cap and Deductible. Alternatively, add a sentence to SPA § 1.1 expanding the definition of "IP Representations" to include "the representations and warranties of Seller set forth in Section 4.12 of the Purchase Agreement." Confirm with the client that this matches what the Board intended.

---

## Issue 2 — Post-Closing Contribution to Facadeline Triggers Novisk's Right to Terminate the TSA

**Where:**
- Board Consent, §§ 1.4 and 7.1–7.2 (pages 1–3)
- TSA, § 1.1, definition of "Change of Control" (page 1)
- TSA, § 11.3 (page 4)
- SPA, § 6.8 (page 8)

**The problem:**

Board Consent § 7.1 authorizes the contribution of all Vesterlite shares to Facadeline Holdings LLC within 60 days after Closing. Section 7.2 provides that after the contribution, Pellanor will hold 55% and Broukond will hold 45% of Facadeline, with Vesterlite as a wholly owned subsidiary of Facadeline.

TSA § 1.1 defines "Change of Control" as a transaction after which "Buyer ceases to own, directly or indirectly, more than fifty percent (50%) of the outstanding voting equity securities of Recipient." After the Post-Closing Contribution, Broukond will own 45% of Vesterlite (indirectly, through Facadeline) — below the 50% threshold.

TSA § 11.3 provides: "Provider may terminate this Agreement or any Service, effective upon written notice to Recipient, if Recipient undergoes a Change of Control without Provider's prior written consent."

**Why it matters for Broukond:**

The entire purpose of the TSA is to give Vesterlite 12 months of ERP, MES, payroll, and logistics support while it migrates off Novisk's systems. If Novisk terminates the TSA within 60 days of Closing (when the Facadeline contribution closes), Vesterlite loses access to its core operating systems with no migration complete. The Exit Plan (TSA § 12.1) requires 60 days just to prepare, and actual migration will take longer. This is an existential operational risk.

Additionally, SPA § 6.8 represents that Seller will provide these services "for a term of 12 months after the Closing Date," but the TSA's Change of Control termination right undercuts that commitment.

**Recommended fix:**

Two options (use both if possible):

1. **Amend TSA § 11.3** to exclude from "Change of Control" any transaction in which Buyer or an Affiliate of Buyer retains the ability to control Recipient's management and policies, or to add a carve-out for the specific Facadeline contribution described in the Board Consent. At minimum, require that Provider's termination right under § 11.3 is subject to a 90-day notice period and that Provider continues to perform through the notice period.

2. **Add a covenant in the SPA** (or as a condition to the Post-Closing Contribution) requiring Novisk to consent in advance to the Facadeline contribution for purposes of TSA § 11.3, or to agree that the contribution will not constitute a Change of Control under the TSA.

If Novisk resists, the fallback is to sequence the transactions: complete the TSA migration before making the contribution. But given the 60-day window in the Board Consent and the practical time needed for IT migration, this is not realistic.

---

## Issue 3 — TSA "Business" Definition Excludes the Kestrel Park Coating Facility

**Where:**
- TSA, § 1.1, definition of "Business" (page 1)
- SPA, § 1.1, definition of "Business" (page 1)
- SPA, § 11.9 (page 11)
- TSA, Schedule A (page 5)

**The problem:**

The SPA defines "Business" as "architectural glass design, fabrication, low-emissivity coating, lamination and sale at Ashby Road and Kestrel Park facilities, including insulated glass unit fabrication at the Ashby Road Facility and the low-emissivity sputter-coating line operated at the Kestrel Park Coating Facility."

The TSA defines "Business" as "the business of fabrication of insulated glass units conducted by Recipient at the Ashby Road Facility as of the Closing Date." Kestrel Park is absent.

The TSA uses this defined term in:
- § 2.2 (standard of performance: services provided "in substantially the same manner" as during the prior 12 months for "the Business");
- § 7.2 (license to use Shared Systems "solely to receive and use the Services in the ordinary course of the Business"); and
- Schedule A, Service A-2 (MES: "production scheduling, work order release and tracking, cutting optimization interfaces, quality data capture and traceability" for "the Business").

SPA § 11.9 provides that in the event of a conflict between the SPA and an Ancillary Agreement, "the Transition Services Agreement shall control with respect to the scope, standard and pricing of the Services."

**Why it matters for Broukond:**

The MES (Service A-2) and ERP (Service A-1) almost certainly support operations at both facilities. The coating line at Kestrel Park generates production data, work orders, and quality records that flow through the same systems. If the TSA "Business" definition is limited to Ashby Road, Novisk could argue it has no obligation to maintain MES support for the Kestrel Park coating line, or that Broukond's use of the systems for Kestrel Park operations exceeds the scope of the license in § 7.2. Given the order of precedence in SPA § 11.9, the TSA's narrower definition would control.

**Recommended fix:**

Amend TSA § 1.1 to define "Business" consistently with the SPA — i.e., to include both the Ashby Road IGU fabrication operations and the Kestrel Park low-emissivity sputter-coating line. Alternatively, add a sentence: "For purposes of this Agreement, 'Business' has the meaning set forth in the Purchase Agreement." This is a one-line fix that should be non-controversial.

---

## Issue 4 — IP Representations Survival Period May Be Inadequate

**Where:**
- SPA, § 9.1 (page 9)
- IP Assignment Agreement, § 6.6 (page 3)

**The problem:**

SPA § 9.1 provides that representations and warranties survive 18 months after Closing, except Fundamental Representations and § 4.15 (Taxes), which survive until 60 days after the applicable statute of limitations.

IP Assignment Agreement § 6.6 states that the IP Representations "survive the Effective Date for the periods set forth in Section 9.1 of the Purchase Agreement for the representations and warranties of Seller." Since the IP Representations are not Fundamental Representations, they get only the 18-month general survival period.

**Why it matters for Broukond:**

Patent title defects, missing inventor assignments, or undisclosed licenses can take years to surface — for example, when a third party challenges the patent, when a continuation application is examined, or when a former employee of Novisk asserts rights. An 18-month window may expire before these issues are discovered. While the IP Representations are uncapped (per the carve-out in § 9.5(b)), they are time-barred after 18 months.

**Recommended fix:**

Negotiate a longer survival period for the IP Representations. A reasonable ask is three to four years, or alignment with the patent term. If Novisk resists a general extension, consider a specific provision in the IP Assignment Agreement (amending § 6.6) that extends survival of the § 6.1(a) (Title) and § 6.1(d) (Inventor Assignments) reps to at least three years, since chain-of-title issues are the most likely to be latent.

---

## Issue 5 — TSA Assignment Clause Is One-Sided in Novisk's Favor

**Where:**
- TSA, § 13.2 (page 4)

**The problem:**

TSA § 13.2 provides: "Recipient may not assign this Agreement or any of its rights or obligations under it without the prior written consent of Provider. Provider may assign this Agreement, in whole or in part, to any Person without the consent of Recipient."

**Why it matters for Broukond:**

Novisk can assign its obligation to provide ERP, MES, payroll, and logistics services to any third party — potentially a less capable provider — without Vesterlite's consent. Meanwhile, Vesterlite cannot assign (e.g., to an Affiliate in connection with the Facadeline reorganization) without Novisk's consent. This asymmetry gives Novisk leverage and creates operational risk.

**Recommended fix:**

Amend TSA § 13.2 to require that Provider may assign only to an Affiliate or to a successor in a sale of all or substantially all of Provider's shared services business, and in each case only to a Person that provides written assurance of equivalent capability. Alternatively, require Recipient's consent (not to be unreasonably withheld) for any assignment by Provider.

---

## Issue 6 — Kestrel Park Guarantee Creates Ongoing Reimbursement Exposure

**Where:**
- SPA, § 6.9 (page 8)
- Board Consent, §§ 6.1–6.2 (pages 2–3)
- SPA, § 4.9(c) (page 4)

**The problem:**

SPA § 6.9 requires Broukond to use "reasonable best efforts" to release Novisk from the Kestrel Park Guarantee at or before Closing. If the release is not obtained, Broukond must: (a) continue using reasonable best efforts post-Closing; (b) not amend the Kestrel Park Lease in a way that increases Novisk's obligations; and (c) **reimburse Novisk for any amounts paid under the guarantee after Closing.**

The Board Consent (§ 6.1) authorizes offering a replacement guaranty or letter of credit "on terms no less favorable to the Corporation than those of the existing guaranty by Novisk." This means Broukond is effectively stepping into Novisk's shoes as guarantor of the Kestrel Park Lease.

**Why it matters for Broukond:**

If the landlord rejects the replacement credit support, Novisk remains on the hook for the Kestrel Park Lease, and Broukond has an open-ended reimbursement obligation. The Kestrel Park facility is the coating line — a core asset of the Business. If Vesterlite defaults on that lease (e.g., due to cash flow issues during integration), Broukond would reimburse Novisk for the guaranty payment, effectively paying twice (once as the tenant's parent and once as the guarantor's reimbursing party).

**Recommended fix:**

This is more of a commercial risk to manage than a drafting fix, but consider:
1. Make the release of the Kestrel Park Guarantee a **condition to Closing** (add to SPA § 8.2) rather than a post-Closing covenant, so Broukond is not forced to close with an unresolved guaranty.
2. If Novisk insists it remain a post-Closing covenant, add a cap on Broukond's reimbursement obligation (e.g., limited to the remaining rent under the Kestrel Park Lease) and a long-stop date after which the obligation terminates.
3. Confirm with the client's real estate team that the landlord is likely to accept a Broukond guaranty or LC before we agree to the current structure.

---

## Issue 7 — Board Consent Financing Cap May Be Tight

**Where:**
- Board Consent, § 5.1 (page 2)
- SPA, § 2.2 (pages 2–3)

**The problem:**

Board Consent § 5.1 caps total funding (borrowings under the Credit Facility plus cash on hand) at $235,000,000. The Purchase Price is $214,000,000. At Closing, Broukond must also pay:
- Indebtedness payoffs (SPA § 2.2(a));
- Transaction Expenses (SPA § 2.2(b)); and
- The Estimated Closing Payment adjustment (SPA § 2.2(c)), which includes Company cash.

If the Indebtedness payoffs and Transaction Expenses are substantial (the SPA does not specify amounts, only that they are set forth in payoff letters and invoices), total cash outlay at Closing could approach or exceed $235M. Additionally, the Post-Closing Contribution to Facadeline (Board Consent § 7) will require Pellanor to contribute cash to the JV, but Broukond's initial funding obligation is unchanged.

**Why it matters for Broukond:**

If actual Closing payments exceed the $235M cap, the Authorized Officers lack authority to fund the transaction without going back to the full Board. This could delay Closing or create a breach of the SPA's sufficiency of funds representation (SPA § 5.4).

**Recommended fix:**

Confirm with the client's CFO the expected Indebtedness payoff amount and Transaction Expenses. If the total could exceed $235M, either (a) increase the cap in the Board Consent before signing, or (b) add a resolution authorizing the Transaction Committee (constituted under Board Consent § 8) to approve funding up to a higher threshold without convening the full Board.

---

## Priority Summary

| Priority | Issue | Document(s) | Action Needed |
|----------|-------|-------------|---------------|
| **Critical** | #1 — IP Reps carve-out mismatch | Board Consent § 1.2.2; SPA §§ 1.1, 9.5(b); IPAA § 6.4 | Amend SPA to add § 4.12 to Cap carve-out |
| **Critical** | #2 — TSA termination via Change of Control | Board Consent §§ 1.4, 7; TSA §§ 1.1, 11.3; SPA § 6.8 | Amend TSA § 11.3 or obtain Novisk consent to Facadeline deal |
| **High** | #3 — TSA "Business" excludes Kestrel Park | TSA § 1.1; SPA §§ 1.1, 11.9 | Conform TSA definition to SPA |
| **High** | #4 — IP Reps survival only 18 months | SPA § 9.1; IPAA § 6.6 | Negotiate 3–4 year survival for title/inventor reps |
| **Moderate** | #5 — One-sided TSA assignment | TSA § 13.2 | Require consent or limit to Affiliates/successors |
| **Moderate** | #6 — Kestrel Park Guarantee exposure | SPA §§ 4.9(c), 6.9; Board Consent § 6 | Make release a Closing condition or cap reimbursement |
| **Low** | #7 — Financing cap may be tight | Board Consent § 5.1; SPA § 2.2 | Confirm payoff amounts; increase cap if needed |

---

## Additional Observations (No Action Required, But Noted)

- **NDA § 10.3** terminates the NDA non-solicit at Closing, so it does not overlap with the SPA § 6.10(b) two-year non-solicit. No conflict.
- **Ashby Road Estoppel § 6.2** confirms no guaranty exists on the Ashby Road Lease, consistent with SPA § 4.9(c). The estoppel is dated November 13, 2026, one week before the scheduled Closing — timely under SPA § 3.2(f).
- **SPA § 6.3** requires HSR filing within 10 Business Days of signing (October 6, 2026), so by approximately October 20, 2026. Confirm the filing was made.
- **TSA Schedule A** total monthly fees are $340,000 ($118K + $96K + $41K + $63K + $22K), or approximately $4.08M over 12 months. This is a meaningful cost but within expectations for a company of this size.