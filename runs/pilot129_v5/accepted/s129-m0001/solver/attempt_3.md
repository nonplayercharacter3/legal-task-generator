# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Soureth Live Entertainment, LLC – Kogoul Systems, Inc. Software License Agreement: Issue Identification and Recommended Fixes

---

## Executive Summary

I have reviewed all seven documents in the matter folder. The arrangement is a 36-month (auto-renewing) software license for Kogoul's KogoulGate ticketing and access-control platform, deployed across four Soureth-owned amphitheaters at an annual subscription fee of $420,000. The platform went live April 6, 2026. On July 11, 2026, a 311-minute outage struck during the second day of Soureth's largest annual event (the Summer Ridge Music Festival at Calderwood Ridge Amphitheater).

I have identified **fifteen issues** ranging from critical to moderate. The most urgent is that **Soureth's Service Credit request appears to be time-barred** under the Schedule's 10-Business-Day deadline. Beyond that, the contract's liability framework provides Soureth with very limited meaningful recovery for the type of failure that just occurred, and several structural provisions (conflicting Show Period definitions, narrow Security Incident definition, unrestricted assignment right, auto-renewal) create ongoing risk.

---

## Issue 1: Service Credit Request Likely Time-Barred

**Where:** Service Level Schedule §4.3; Soureth Service Credit Notice Letter (dated August 28, 2026), §1.2 and §12.1(a)

**Why it matters:** Schedule §4.3 requires Licensee to request a Service Credit "within ten (10) Business Days after the end of the calendar month in which the Service Level Failure occurred," and states that "[s]ervice Credits not requested in accordance with this Section 4.3 are waived." The Service Level Failure occurred in July 2026, which ended on Friday, July 31, 2026. Counting 10 Business Days from July 31 yields a deadline of **Friday, August 14, 2026**. The notice letter is dated **August 28, 2026**—ten Business Days after the deadline. On its face, the $7,000 Service Credit has been waived.

This is the single most time-sensitive issue in the file. If Kogoul raises the deadline as a defense, Soureth's only monetary recovery for the July 11 outage may be zero.

**Recommended fix:**
- Immediately assess whether any tolling or waiver argument is available. Potential (though weak) angles: (a) Kogoul's own monthly service level report under Schedule §7.1 was also due within 10 Business Days of month-end (i.e., by August 14); if Kogoul failed to deliver it, Soureth could argue it lacked the information needed to make a compliant request; (b) Kogoul's conduct (e.g., failure to deliver the required root cause analysis under Schedule §3.7, which was due 5 Business Days after Resolution on or about July 16) could support an equitable estoppel or waiver argument under Agreement §18.8.
- If the credit is truly time-barred, document the issue internally and use it as leverage in broader negotiations (see Issues 2 and 3 below). The fact that Soureth's own counsel missed the deadline is not something to lead with, but the underlying operational failure and Kogoul's missed RCA obligation strengthen Soureth's negotiating position.
- Going forward, implement an internal calendar trigger: the day after each month-end, start the 10-Business-Day clock and assign ownership for drafting any Service Credit request.

---

## Issue 2: Service Credits Are the Sole and Exclusive Remedy for Availability Failures

**Where:** Service Level Schedule §4.5 ("Service Credits are Licensee's sole and exclusive remedy for any Service Level Failure"); Schedule §4.6 (cap of 50% of Monthly Fee = $17,500); Agreement §12.2 (exclusion of consequential damages including "loss of profits, revenue, business, goodwill"); Agreement §12.1 (liability cap of 12 months' fees = $420,000)

**Why it matters:** The July 11 outage lasted 311 minutes during Soureth's largest festival. The documented impacts include: a 40-minute delay to main stage programming requiring adjustment of three artists' set times; over 1,100 fan complaints; discretionary goodwill credits and refunds; additional staffing costs; and materially below-projection food, beverage, and merchandise revenue (Letter §10.1). Under the current contract structure, Soureth's **entire** recovery for this event is a Service Credit of $7,000 (or $17,500 at the absolute monthly cap). All consequential losses—lost revenue, artist breach exposure, sponsor relationship damage, fan goodwill—are excluded by Schedule §4.5 and Agreement §12.2.

For an event business where a single night's failure can cost six figures in direct and indirect losses, this allocation is severely one-sided.

**Recommended fix:**
- Negotiate a carve-out from Schedule §4.5 for Show Period Downtime exceeding a threshold (e.g., 60 minutes). For such events, Service Credits should be a floor, not a ceiling, and Soureth should be able to pursue direct damages (still subject to the Agreement §12.1 cap, but with the consequential damages exclusion narrowed to exclude lost event-day revenue and documented out-of-pocket mitigation costs).
- Alternatively, increase the Service Credit cap in Schedule §4.6 from 50% to 100% of Monthly Fee, and add a tier for Show Period Downtime exceeding 4 hours that triggers a percentage-of-annual-fee credit (e.g., 10% of the Annual Subscription Fee = $42,000).
- At minimum, add a right to terminate the affected SOW without penalty if Show Period Downtime exceeds 4 hours on two or more occasions in any 12-month period.

---

## Issue 3: Conflicting "Show Period" Definitions

**Where:** Agreement §1.1 (defines "Show Period" as "the period beginning four (4) hours before doors open for any Event and ending two (2) hours after its scheduled end"); Service Level Schedule §1.2 (defines "Show Period" as "the hours of 6:00 p.m. to 11:59 p.m. Eastern Time on each Friday and Saturday on which an Event is scheduled at a Licensed Venue"); Agreement §2.3 (order of precedence: Schedule prevails over Agreement "in any conflict or inconsistency concerning support, service availability or Service Credits")

**Why it matters:** These two definitions produce materially different results:

| Scenario | Agreement Definition | Schedule Definition |
|---|---|---|
| Festival (doors 1:00 p.m., curfew 11:00 p.m., Fri–Sun) | 9:00 a.m. to 1:00 a.m. each day | 6:00 p.m. to 11:59 p.m. Fri & Sat only |
| Sunday event | Covered | **Not covered at all** |
| Matinee (doors 12:00 p.m., end 3:00 p.m.) | 8:00 a.m. to 5:00 p.m. | Not covered (before 6:00 p.m.) |
| Late-night event (doors 8:00 p.m., end 1:00 a.m.) | 4:00 p.m. to 3:00 a.m. | 6:00 p.m. to 11:59 p.m. only (misses 12:00–1:00 a.m.) |

Because Agreement §2.3 gives the Schedule priority for "support, service availability or Service Credits," the **narrower Schedule definition controls** for:
- The Show Period Multiplier on Service Credits (Schedule §4.2)
- The exclusion of Emergency Maintenance from Excluded Downtime (Schedule §2.3(b))
- On-call engineering support under Agreement §6.3 (which is "support")

For the July 11 outage, 311 minutes of Downtime occurred, but only 118 minutes (6:00 p.m. to 7:58 p.m.) fell within the Schedule's Show Period. Under the Agreement's broader definition, the entire 311 minutes would have qualified (doors opened at 1:00 p.m., so the Show Period began at 9:00 a.m.). The multiplier still applies (any Downtime during a Show Period triggers it), but the broader definition would matter in scenarios where Downtime occurs entirely before 6:00 p.m. on a Saturday or at any time on a Sunday.

**Recommended fix:**
- Amend Schedule §1.2 to adopt the Agreement's event-specific definition: "Show Period means, for each Event, the period beginning four (4) hours before doors open and ending two (2) hours after its scheduled end time, as entered in the Platform's event management module."
- If Kogoul resists, at minimum add Sunday to the fixed-window definition and extend the window to 4:00 p.m. to 12:59 a.m. to capture the reality of amphitheater event timing.

---

## Issue 4: Licensor May Assign Without Consent

**Where:** Agreement §16.2 ("Licensor may assign this Agreement, or any of its rights or obligations hereunder, without Licensee's consent to any person.")

**Why it matters:** Soureth is entering a 36-month (potentially 72+ month with auto-renewals) dependency on Kogoul for ticketing and access control at its four owned venues. If Kogoul is acquired by a competitor of Soureth, by a financially weaker entity, or by a company that deprioritizes the venue ticketing vertical, Soureth has no consent right and no termination trigger. Combined with the exclusivity clause (Issue 9), Soureth could be locked into a degraded service with no exit.

**Recommended fix:**
- Amend §16.2 to require Licensee's prior written consent (not to be unreasonably withheld) for any assignment, or at minimum:
  - Prohibit assignment to any Competing Service provider (as defined in Agreement §1.1);
  - Provide Licensee a termination right (with pro-rata refund of prepaid fees) if the assignee's enterprise value is less than 50% of Licensor's at the time of assignment, or if the assignee is a direct competitor of Licensee;
  - Require 30 days' prior written notice of any assignment.

---

## Issue 5: "Security Incident" Defined Too Narrowly

**Where:** Quality Agreement §4.1 ("'Security Incident' means any unauthorized acquisition of Cardholder Data from the production environment of the Platform.")

**Why it matters:** The Quality Agreement's robust incident notification (48 hours, §4.3), forensic investigation (§4.5(b)), written incident report (§4.5(d)), CAPA trigger (§9.1(a)), and Licensee cooperation rights (§4.6) **only activate** for unauthorized acquisition of Cardholder Data. The following would NOT be a "Security Incident" under this definition:
- A ransomware attack that encrypts Licensee Data (fan emails, purchase histories, seating maps) without exfiltrating card data
- A data breach exposing fan personal information (names, emails, phone numbers) subject to the Tennessee Information Protection Act, NY SHIELD Act, or CCPA
- An availability attack (DDoS) that takes the Platform offline
- Unauthorized access to the production environment that is detected and contained before data is acquired

Given that Licensee Data includes "fan contact details, purchase histories, pricing and inventory data" (Agreement §1.1), a breach of that data would trigger state data protection notification obligations for Soureth, yet Kogoul's contractual incident response duties would not be engaged.

**Recommended fix:**
- Redefine "Security Incident" in Quality Agreement §4.1 to mean: "any (a) unauthorized access to, acquisition of, use of, disclosure of, or processing of Licensee Data or Cardholder Data; (b) any Security Incident as defined under Data Protection Laws; or (c) any event that results in the Platform being unavailable for more than thirty (30) minutes due to a cyberattack, malware, or unauthorized access."
- This ensures the notification, investigation, CAPA, and cooperation obligations apply to the full range of threats Soureth actually faces.

---

## Issue 6: Auto-Renewal for Successive 36-Month Terms

**Where:** Statement of Work §5.1 (initial term: 36 months from Go-Live Date = April 6, 2026 through April 5, 2029); SOW §5.2 (auto-renews for successive 36-month Renewal Terms); SOW §1.2 ("Non-Renewal Window" = 30 days ending 120 days before expiry)

**Why it matters:** If Soureth misses the Non-Renewal Window (approximately December 6, 2028 through January 4, 2029), it is locked in for another 36 months (through April 2032) at the same $420,000 annual fee. The initial 36-month term plus one auto-renewal creates a potential 72-month commitment. For a platform that has already demonstrated a significant reliability failure (July 11), this lock-in is risky. There is no performance-based exit right short of a "material breach" under Agreement §14.2, which is a high bar.

**Recommended fix:**
- **Immediate action:** Calendar the Non-Renewal Window (target: begin internal review by September 2028; send notice no later than January 4, 2029). Assign ownership to the COO's office.
- **Negotiated fix:** Amend SOW §5.2 to provide for 12-month (not 36-month) Renewal Terms, or extend the Non-Renewal Window to 180 days before expiry.
- **Structural fix:** Add a termination right if the Platform fails to meet the Monthly Availability commitment in three or more calendar months in any 12-month period, or if a Show Period Downtime exceeding 4 hours occurs twice in any 12-month period.

---

## Issue 7: Liability Cap Inadequate for the Event Industry

**Where:** Agreement §12.1 (cap = total fees paid or payable in the 12 months preceding the claim = $420,000); Agreement §12.2 (consequential damages excluded); Agreement §12.3 (exceptions: payment obligations, indemnification, Security Incident liability, fraud/gross negligence/wilful misconduct)

**Why it matters:** The four Licensed Venues have a combined capacity of over 62,000 (SOW §2.1; Press Release §1.3). A single sell-out night at Calderwood Ridge (20,000 capacity) can generate $2M–$5M+ in gross ticket revenue plus significant F&B and merchandise. If the Platform fails during a major event and Soureth must refund tickets, pay artist penalties for delayed shows, or lose sponsor commitments, the $420,000 cap is a fraction of the potential loss. The only carve-out that might help is §12.3(c) (Security Incident liability), but as noted in Issue 5, the Security Incident definition is too narrow to cover most operational failures.

**Recommended fix:**
- Negotiate a "super-cap" of 3x the standard cap (i.e., $1.26M) for claims arising from Downtime during a Show Period.
- Alternatively, tie the cap to the gross ticket revenue of the affected Event(s) rather than a fixed fee multiple.
- Ensure the Security Incident carve-out in §12.3(c) is expanded in line with the redefinition recommended in Issue 5.

---

## Issue 8: Soureth Not Additional Insured on Tech E&O or Cyber Policies

**Where:** Certificate of Insurance §4.1 (summary table: "Addl Insd" column shows "Y" only for Insurer A – CGL; "N" for Insurer C – Tech E&O and Insurer D – Cyber); Certificate §6.2 (confirms additional insured status under CGL only); Agreement §13.2 (requires additional insured status on CGL only)

**Why it matters:** If a Platform failure or data breach causes third-party claims against Soureth—for example, fans suing for negligent handling of personal data, an artist suing for breach of performance schedule due to a ticketing failure, or a sponsor claiming lost exposure—Soureth cannot directly access Kogoul's $5M Tech E&O policy or $5M Cyber policy. Soureth would need to sue Kogoul contractually, and Kogoul would then tender to its insurers. This adds time, cost, and uncertainty. The CGL additional insured status only helps for bodily injury and property damage claims.

**Recommended fix:**
- Amend Agreement §13.2 to require Soureth to be named as an additional insured (or, if the policy form doesn't permit true additional insured status for tech/cyber, as a "certified claimant" or "loss payee") under both the Tech E&O and Cyber policies.
- If Kogoul resists, require that the Tech E&O and Cyber policies include a "contractual liability" endorsement that expressly covers Kogoul's indemnification obligations to Soureth under the Agreement (the Cyber policy already has BCS-CYB 118 for privacy obligations, per Certificate Attachment B §B.4, but the Tech E&O policy's contractual liability coverage should be confirmed).
- Request copies of the full policy forms (not just the certificate) to verify scope.

---

## Issue 9: Exclusivity Clause Is Overly Broad

**Where:** Agreement §3.4 ("during the Term Licensee shall not, and shall cause its Affiliates not to, use, license or procure any Competing Service anywhere in the world"); Agreement §1.1 ("Competing Service" includes "any software or service providing ticketing, access control, fan relationship management or marketing automation functionality, whether provided by a third party, by Licensee or an Affiliate of Licensee, or on a hosted, on-premises or other basis")

**Why it matters:** Soureth is a promoter that "promotes concerts, festivals and touring events" (Press Release §10.1) and "owns and operates amphitheaters and other live event venues" (Agreement Recital B). The exclusivity clause prevents Soureth from using ANY ticketing or access-control system—wherever in the world—for the entire Term. If Soureth promotes an event at a venue it does not own (and which is not a Licensed Venue), or if it acquires a new venue not yet added to the SOW, it cannot use a different ticketing platform for that event. This restricts Soureth's business flexibility well beyond the scope of the KogoulGate deployment.

**Recommended fix:**
- Limit the exclusivity to the Licensed Venues: "during the Term, Licensee shall not use any Competing Service for Events at the Licensed Venues."
- Add a carve-out: "provided that Licensee may use a Competing Service for events at venues that are not Licensed Venues under this Agreement."
- Add a termination trigger: if Kogoul fails to meet the Monthly Availability commitment in three or more months in any 12-month period, the exclusivity obligation is suspended for the following 12 months.

---

## Issue 10: Offline Validation Mode Has No Performance Guarantee

**Where:** Service Level Schedule §2.5 (requires Licensor to "maintain the offline validation mode" but provides no synchronization frequency, accuracy guarantee, or remedy for stale manifests); Quality Agreement §3.3(c) (requires verification that offline mode "continues to operate in accordance with the Documentation" before each Update); Letter §7.1–7.3 (documents the July 11 failure of offline validation due to stale cached manifests); Press Release §2.4 (publicly represents offline backup as reliable)

**Why it matters:** The July 11 incident revealed that offline validation mode—marketed to fans and venue staff as a safety net—failed in practice because cached manifests had not been synchronized with the latest ticket releases and transfers. The contract requires Kogoul to "maintain" the feature but sets no standard for how current the cached data must be, how frequently synchronization occurs, or what happens when it fails. Meanwhile, the press release has publicly told fans that "scanners can keep validating tickets against a list stored on the device," creating expectations that the contract does not backstop.

**Recommended fix:**
- Add a specific requirement in the Schedule or a change order: cached manifests on Scanning Equipment shall synchronize with the Platform no less than every fifteen (15) minutes during a Show Period and no less than every sixty (60) minutes at all other times.
- Require Kogoul to confirm manifest synchronization status before each designated major event (tie into the change freeze process in Schedule §5.4).
- Add a specific remedy: if offline validation mode fails to validate a ticket that was validly issued or transferred within 24 hours before the Show Period, the affected Downtime shall be treated as Severity Level 1 regardless of whether the Platform itself is Available.
- Update the press release FAQ (or issue a corrected statement) to accurately reflect the limitations of offline validation.

---

## Issue 11: Change Freeze Limitations May Be Insufficient

**Where:** Service Level Schedule §5.4 (change freeze: up to 72 hours, up to 12 major events per calendar year, requires 10 Business Days' advance written notice)

**Why it matters:** The Summer Ridge Music Festival is a three-day event (Friday through Sunday). The 72-hour freeze window (Thursday 12:00 p.m. to Sunday 12:00 p.m., as confirmed in Letter §2.2) just barely covered it. However:
- If a festival were four days, 72 hours would be insufficient.
- The 12-events-per-year cap may not cover all of Soureth's major events across four venues (a busy amphitheater operator could easily have 15–20 headliner shows per venue per season).
- The 10-Business-Day advance notice means Soureth must designate major events more than two weeks in advance, which may not align with artist booking timelines.

**Recommended fix:**
- Increase the freeze duration to 96 hours (4 days) to accommodate multi-day festivals.
- Increase the annual cap from 12 to 24 major events.
- Reduce the advance notice from 10 Business Days to 5 Business Days.
- Clarify that the freeze covers the full duration of a multi-day event plus 12 hours on each side.

---

## Issue 12: Data Return and Deletion Window Is Short and Vague

**Where:** Agreement §8.8 (upon expiry/termination, Licensee has 60 days to request export; thereafter, Licensor deletes "in accordance with its standard data retention procedures, except to the extent retention is required by Applicable Law")

**Why it matters:** Licensee Data includes fan contact details, purchase histories, pricing data, seating maps, and access-control scan records—assets that are critical to Soureth's fan relationship management and operational planning. A 60-day window is short for a company that may be in the midst of transitioning to a new platform (the transition assistance period under Agreement §14.6 is 90 days, which exceeds the data return window). The reference to "standard data retention procedures" is undefined and could mean Kogoul retains data indefinitely in backup systems without a clear deletion timeline.

**Recommended fix:**
- Extend the export request window from 60 days to 180 days after termination.
- Require Kogoul to provide written confirmation of deletion within 30 days after the export window closes, specifying the systems from which data was deleted and any retention required by Applicable Law.
- Clarify that "standard data retention procedures" shall not exceed 90 days from the end of the export window, except where Applicable Law requires longer retention (in which case Kogoul shall isolate and protect the retained data).

---

## Issue 13: Transition Assistance at Uncapped Rates

**Where:** Agreement §14.6 (transition assistance for up to 90 days "at Licensor's then-current professional services rates"); SOW §4.5 (sets specific hourly rates: Solutions Architect $275, Implementation Engineer $225, Project Manager $195, Trainer $165)

**Why it matters:** If Soureth terminates or lets the agreement expire, it needs Kogoul's cooperation to migrate Licensee Data and ticket Events then on sale to a successor system. Kogoul can charge its "then-current" rates, which could be significantly higher than the SOW rates if Kogoul increases its price list during the Subscription Term. In a contested exit scenario, this gives Kogoul leverage.

**Recommended fix:**
- Amend §14.6 to cap transition assistance rates at the rates set out in SOW §4.5, or at those rates plus 10%.
- Require Kogoul to make the Platform available during the transition period at no additional Subscription Fee (the current language says "on the terms of this Agreement," which is ambiguous as to whether fees continue to accrue).

---

## Issue 14: Press Release Creates Public Representations That Exceed Contractual Commitments

**Where:** Joint Press Release §2.4 (offline backup: "scanners can keep validating tickets against a list stored on the device"); §5.2 (load testing: "load-tested the platform at on-sale volumes well above what these venues typically see"); §2.3 (validation speed: "well under one second per ticket"); Agreement §18.2 (publicity requires mutual written approval)

**Why it matters:** The press release was approved by both parties (Press Release §1.4), so it was authorized under Agreement §18.2. However, the representations it makes to the public create expectations that, if not met, reflect poorly on Soureth specifically (as the venue operator fans interact with). The July 11 incident already undermined the offline backup representation. If a future on-sale fails or validation is slow, media and fans will cite the press release. Soureth, as the face of the operation, bears the reputational risk while Kogoul's contractual liability is capped at $420,000 and consequential damages are excluded.

**Recommended fix:**
- Add a sentence to the press release (or issue a supplemental statement) clarifying that the platform is subject to the service levels set out in the parties' agreement and that, like all technology systems, it is not infallible.
- Internally, ensure that venue staff messaging to fans during incidents does not contradict the press release but also does not over-promise.
- In any future amendment or renewal, require that public representations about platform capabilities be consistent with the contractual SLAs.

---

## Issue 15: Surplus Lines Insurance for Tech E&O and Cyber Coverage

**Where:** Certificate of Insurance, Attachment C §C.2 ("The policies issued by Insurers C and D were placed with eligible surplus lines insurers through a licensed excess line broker, in accordance with Article 21 of the New York Insurance Law. Policies issued by non-admitted insurers are not protected by the New York Property/Casualty Insurance Security Fund."); Attachment C §C.1 (Insurer C – Meridian Specialty: "Surplus lines (eligible)"; Insurer D – Bastion Cyber: "Surplus lines (eligible)")

**Why it matters:** The two most important policies for Soureth's risk profile—$5M Tech E&O and $5M Cyber—are issued by non-admitted (surplus lines) insurers. If either insurer becomes financially insolvent, Soureth (and Kogoul) cannot look to the NY Property/Casualty Insurance Security Fund for protection. While both insurers currently hold A.M. Best ratings of A or A- (Attachment C §C.1), surplus lines carriers are generally smaller and less regulated than admitted carriers. The A.M. Best rating for Insurer D (Bastion Cyber) is A- X, the lowest in the stack, and the Agreement requires only "A- VII or better" (Agreement §13.1), so it technically complies but sits at the minimum threshold.

**Recommended fix:**
- Require Kogoul to maintain the Tech E&O and Cyber policies with insurers rated A (Excellent) or better with a Financial Size Category of at least XII, or with admitted carriers.
- Alternatively, require Kogoul to maintain a letter of credit or parent company guarantee in an amount equal to the self-insured retentions ($100,000 for Tech E&O; $150,000 for Cyber) to protect against insurer insolvency.
- Monitor A.M. Best ratings annually (the certificate notes in Attachment C §C.3 that the producer does not monitor ratings for Soureth's benefit).

---

## Summary Table

| # | Issue | Document(s) / Section(s) | Severity |
|---|---|---|---|
| 1 | Service Credit request time-barred | Schedule §4.3; Letter (Aug 28) | **Critical** |
| 2 | Service Credits = exclusive remedy | Schedule §4.5, §4.6; Agreement §12.1–12.2 | **Critical** |
| 3 | Conflicting Show Period definitions | Agreement §1.1, §2.3; Schedule §1.2 | **Critical** |
| 4 | Unrestricted Licensor assignment | Agreement §16.2 | Significant |
| 5 | Narrow Security Incident definition | Quality Agreement §4.1 | Significant |
| 6 | 36-month auto-renewal | SOW §5.1–5.2, §1.2 | Significant |
| 7 | Liability cap inadequate | Agreement §12.1–12.3 | Significant |
| 8 | No additional insured on Tech/Cyber | Certificate §4.1, §6.2 | Significant |
| 9 | Overly broad exclusivity | Agreement §3.4, §1.1 | Moderate |
| 10 | No offline validation guarantee | Schedule §2.5; Quality Agt §3.3(c); Letter §7 | Moderate |
| 11 | Change freeze limitations | Schedule §5.4 | Moderate |
| 12 | Short/vague data return window | Agreement §8.8 | Moderate |
| 13 | Uncapped transition assistance rates | Agreement §14.6; SOW §4.5 | Moderate |
| 14 | Press release exceeds contractual commitments | Press Release §2.4, §5.2; Agreement §18.2 | Moderate |
| 15 | Surplus lines insurance | Certificate, Attach. C §C.1–C.2 | Low–Moderate |

---

## Recommended Next Steps (Priority Order)

1. **Today:** Assess the Service Credit deadline issue (Issue 1). Determine whether Kogoul has already responded to the August 28 letter and whether it has raised the timeliness defense. If not yet raised, consider whether to proactively address it or wait.
2. **This week:** Calendar the Non-Renewal Window for the SOW (target: begin internal review by Q3 2028) (Issue 6).
3. **Before next monthly project manager meeting (Agreement §4.2; Schedule §7.3):** Raise Issues 2, 3, 5, 9, 10, and 11 as agenda items. Frame as operational improvements learned from the July 11 incident, not as disputes.
4. **Before next renewal or amendment cycle:** Package Issues 4, 7, 8, 12, 13, and 15 as a comprehensive amendment proposal.
5. **Ongoing:** Monitor Kogoul's delivery of the root cause analysis (Schedule §3.7), the CAPA (Quality Agreement §9.1(b)), and the manifest synchronization fix (Letter §7.2). Track whether Kogoul's performance improves before the next major event.