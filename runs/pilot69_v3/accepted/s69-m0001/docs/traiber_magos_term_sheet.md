# TERM SHEET

## ThermaLogic Edge Embedded Software License

**Between Magos Controls, Inc. and Traiber Liquid Cooling Systems, Inc.**

**Term Sheet Date:** April 17, 2026
**Status:** Non-binding, except as provided in Section 15

---

## 1. INTRODUCTION

1.1 **Purpose.** This term sheet (this "**Term Sheet**") summarizes the principal terms that the parties have discussed for a proposed license, support and integration relationship. Under it, Magos Controls, Inc. would license its ThermaLogic Edge thermal-control software to Traiber Liquid Cooling Systems, Inc. for embedding in the controllers of Traiber's coolant distribution units.

1.2 **Parties.**

| | Licensor | Licensee |
|---|---|---|
| Legal name | Magos Controls, Inc. ("**Magos**") | Traiber Liquid Cooling Systems, Inc. ("**Traiber**") |
| Jurisdiction of organization | Delaware | Delaware |
| Principal place of business | 2200 Meridian Park Drive, Suite 400, Wilmington, Delaware 19801 | 1475 Foundry Row, Allentown, Pennsylvania 18102 |
| Business lead | Brendan K. Sallow, Account Executive | Owen J. Rastelli, Program Manager |
| Legal contact | General Counsel | Chief Legal Officer |

1.3 **Nature of this Term Sheet.** This Term Sheet is a statement of intent only. It does not create a binding obligation on either party to enter into any transaction, except for the provisions identified in Section 15 as binding. The parties' rights and obligations for the proposed transaction will arise only under definitive written agreements signed by authorized representatives of both parties (the "**Definitive Agreements**").

1.4 **Background.** Traiber currently ships its coolant distribution units with controller software that Traiber developed internally. Traiber has evaluated third-party thermal-control platforms. It has selected ThermaLogic Edge, subject to agreement on definitive terms, to replace its internal software across its coolant distribution unit product line. Magos has proposed to support the transition with integration engineering services and ongoing support.

## 2. PROPOSED TRANSACTION STRUCTURE

2.1 **Definitive Agreements.** The parties expect to document the transaction in the following instruments:

(a) a software license agreement (the "**License Agreement**") containing the license grant, restrictions, fees framework, warranties, indemnities, limitation of liability, confidentiality, data protection, term, termination and general terms;

(b) a service level schedule setting out support, maintenance, availability, security and incident response commitments and service credits;

(c) an order form setting out the annual license fee, deployment entitlements, seat quantities and rates;

(d) an integration statement of work for the initial integration of the software into Traiber's coolant distribution units; and

(e) a quality agreement covering software quality management, release validation, change notification, defect tracking and corrective and preventive action.

2.2 **Target Signing and Effective Date.** The parties will work toward signing the Definitive Agreements in late June 2026. They intend the License Agreement to take effect on July 1, 2026.

2.3 **Drafting Responsibility.** Magos will prepare first drafts of the License Agreement, service level schedule, order form and integration statement of work. Traiber will prepare the first draft of the quality agreement, based on its supplier quality templates. Each party will deliver its first drafts within fifteen (15) business days after both parties sign this Term Sheet.

## 3. LICENSED SOFTWARE

3.1 **Software.** The licensed software will be Magos's ThermaLogic Edge thermal-control software, version 4.x, and Updates (the "**Licensed Software**"). It will be provided in object code form, together with the runtime libraries, configuration utilities, development kits, tools and documentation that Magos provides for use with that software.

3.2 **Updates.** "Updates" will mean bug fixes, patches, workarounds, maintenance releases, minor version releases and security fixes for ThermaLogic Edge version 4.x that Magos makes generally available or delivers to Traiber during the term. Major version releases (version 5.0 and later) are not included. The parties will discuss terms for any later major version separately.

3.3 **Tools.** The parties have discussed the following tools for inclusion in the license:

| Tool | Proposed quantity |
|---|---|
| ThermaLogic Edge Development Kit | 25 named engineering seats |
| ThermaLogic Edge Configuration Studio | 40 named seats |
| Production Loader Utility | 6 production line stations |

3.4 **Supported Platforms.** Magos will support the Licensed Software on Traiber's TCB-310 and TCB-410 control boards and its TCB-120 auxiliary controller. Magos will also support it on the third-party industrial PLC gateway module identified in the Magos documentation. The definitive order form will list the supported platforms and the releases supported on each.

## 4. LICENSE GRANT

4.1 **Embedded License.** Magos will grant Traiber a non-exclusive, non-transferable license during the term. Under it, Traiber may:
- install, compile, configure and load the Licensed Software onto the controllers of Traiber's products;
- reproduce it in object code form as needed to embed it in those products; and
- distribute it, solely as embedded in those products, to Traiber's customers, distributors and resellers.

4.2 **Development License.** Traiber will receive a license to use the development kits, configuration utilities and test tools at its engineering facilities. This license will cover designing, testing, validating and supporting the integration of the Licensed Software.

4.3 **End Users and Contractors.** Traiber may sublicense end customers to use the Licensed Software as embedded in Traiber products, under end-user terms at least as protective of Magos as the License Agreement. Traiber may also permit its contract manufacturers and service contractors to load and reproduce the Licensed Software on Traiber's behalf, subject to written confidentiality and use restrictions.

4.4 **Restrictions.** The License Agreement will contain customary restrictions. These will cover reverse engineering, standalone distribution, removal of proprietary notices, circumvention of license keys and service bureau use. They will allow configuration of parameters and setpoints through Magos's documented tools and interfaces.

4.5 **Open Source.** Magos will identify open source components in the Licensed Software. Magos will confirm that its use of those components does not require Traiber to disclose or license the source code of any Traiber product.

## 5. EXCLUSIVITY

5.1 **Traiber Covenant.** During the initial term, Traiber will use the Licensed Software as the sole thermal-control software platform for coolant distribution units sold in the United States and Canada. During that period, Traiber will not use, develop or license any third-party or internally developed thermal-control software as the primary control software for those units.

5.2 **Transition Period.** The covenant in Section 5.1 will not apply to units that ship with Traiber's existing internal controller software during the integration period. It will apply to each coolant distribution unit product family from the production release of that family on the Licensed Software. Until then, Traiber may continue to ship, support and maintain its existing internal software for that family.

5.3 **Excluded Activities.** The covenant in Section 5.1 will not restrict any of the following:
- support, maintenance and field updates of coolant distribution units already installed that run Traiber's legacy software;
- research and evaluation activities that do not result in commercial shipment; or
- products other than coolant distribution units, or coolant distribution units sold outside the United States and Canada.

5.4 **Consideration.** Traiber's agreement to the covenant in Section 5.1 reflects the fixed annual license fee and the fee protections in Section 7. The parties will confirm the final form of the covenant in the License Agreement.

## 6. INTEGRATION SERVICES

6.1 **Scope.** Magos will provide integration, configuration and engineering services for the initial migration of Traiber's coolant distribution units to the Licensed Software. The services are expected to cover:
- discovery and requirements;
- platform integration;
- product configuration;
- verification and validation support; and
- production release support, followed by a hypercare period.

6.2 **In-Scope Products.** The parties expect the initial integration to cover the following product families:

| Product family | Models | Controller platform |
|---|---|---|
| TRX in-rack CDU | TRX-150, TRX-250 | TCB-310 |
| TRF facility CDU | TRF-800, TRF-1200, TRF-2000 | TCB-410 |
| TRF auxiliary pump skid | TRF-AUX | TCB-120 |

6.3 **Commercial Basis.** Magos has indicated that it will price the initial integration at a fixed fee of approximately $800,000, payable on milestones. Additional in-scope effort will be charged on a time-and-materials basis at agreed hourly rates, subject to a not-to-exceed amount. The parties will agree the detailed milestones, deliverables, acceptance criteria and division of materials in the integration statement of work.

6.4 **Target Schedule.** Magos's indicative schedule provides for production release of the TRX family in early 2027 and of the TRF family in the second calendar quarter of 2027. The integration statement of work will set out the binding milestone dates.

6.5 **Key Personnel.** Magos will name key personnel for the integration and will not replace them without notice and a handover period.

## 7. FEES AND PAYMENT

7.1 **Annual License Fee.** The annual license fee will be $1,840,000 per contract year. It will include:
- premier support and maintenance;
- all Updates made available during the contract year;
- the tool seats and stations in Section 3.3;
- an included annual deployment volume of 6,000 controllers; and
- 40 hours of remote technical training per contract year.

7.2 **Additional Deployment Units.** Controllers shipped above the included volume in a contract year will be charged on a tiered per-unit basis. The parties have discussed the following tiers:

| Cumulative units in the contract year | Fee per additional unit |
|---|---|
| 6,001 to 8,000 | $265 |
| 8,001 to 12,000 | $235 |
| 12,001 and above | $210 |

7.3 **Fee Protection.** The annual license fee and per-unit fees will be fixed for each contract year of the initial term. In any renewal term, increases will be capped at the lesser of four percent (4%) and the annual change in CPI-U.

7.4 **Invoicing and Payment.** Magos will invoice the annual license fee annually in advance. It will invoice additional deployment fees quarterly in arrears, based on Traiber's quarterly deployment reports. It will invoice services fees as provided in the integration statement of work. Traiber will pay undisputed invoices within forty-five (45) days after receipt, and may withhold amounts disputed in good faith.

7.5 **Records and Audit.** Traiber will keep records of units shipped with the Licensed Software. Magos may audit those records through an independent accountant not more than once per year, on reasonable notice.

7.6 **Taxes.** Fees will exclude taxes. Traiber will bear applicable sales, use and similar taxes, other than taxes on Magos's net income.

## 8. SUPPORT, SERVICE LEVELS AND QUALITY

8.1 **Support.** Magos will provide second-line and third-line support for the Licensed Software. Traiber will provide first-line support to its customers. Support for critical cases will be available twenty-four (24) hours a day, seven (7) days a week.

8.2 **Service Levels.** The service level schedule will set out:
- severity definitions;
- response, workaround and resolution targets;
- availability commitments for the Magos-hosted portal, licensing, update distribution and diagnostics services;
- security fix timeframes; and
- service credits for missed targets.

Repeated failure to meet critical service levels will give Traiber a termination right.

8.3 **Operation Without Hosted Services.** The control, monitoring, alarm and safety functions of the Licensed Software, as embedded in Traiber products, must continue to operate if Magos's hosted services are unavailable. Any license key validation will include an offline grace period.

8.4 **Supported Versions.** Magos will support the current minor release of version 4.x and the preceding minor release for not less than eighteen (18) months after the current minor release becomes generally available.

8.5 **Change Notification.** Magos will give at least ninety (90) days' advance notice of changes that materially alter control behavior, supported platforms or interfaces with Traiber products. Urgent security fixes will be notified as early as practicable.

8.6 **Quality.** The quality agreement will allocate quality responsibilities between the parties. It will provide for release criteria, release packages with software bills of materials and hash values, defect tracking, corrective and preventive action, audits and quarterly quality reviews.

8.7 **Certification Support.** Magos will provide the technical documentation and test evidence reasonably required for product safety certification of Traiber products that incorporate the Licensed Software.

## 9. INTELLECTUAL PROPERTY AND DATA

9.1 **Ownership.** Magos will retain ownership of the Licensed Software, the documentation and all modifications and derivative works of them. Traiber will retain ownership of its products, excluding the embedded Licensed Software, and of the materials it contributes.

9.2 **Integration Deliverables.** Deliverables that modify, configure or extend the Licensed Software will be owned by Magos and licensed to Traiber as part of the Licensed Software. Traiber-specific documentation, test reports and data will be owned by Traiber once paid for.

9.3 **Operational Data.** Traiber will own the operational, telemetry, performance, alarm and configuration data generated by its products. Magos will use that data only to perform its obligations and will not use it for third parties.

9.4 **Security.** Magos will maintain an information security program consistent with recognized industry standards. It will follow secure development practices and will maintain incident response procedures. The service level schedule will describe these in more detail.

## 10. WARRANTIES AND REMEDIES

10.1 **Software Warranty.** Magos will warrant that the Licensed Software will perform materially in accordance with its documentation on supported platforms for twelve (12) months after delivery of each version or Update. If Magos cannot correct a material nonconformity, Traiber may terminate and receive a refund of prepaid fees.

10.2 **Malicious Code.** Magos will warrant that the Licensed Software will not contain malicious code or undisclosed disabling mechanisms when delivered.

10.3 **Services Warranty.** Magos will warrant that it will perform its services in a professional and workmanlike manner.

10.4 **Disclaimer.** The License Agreement will contain a customary disclaimer of implied warranties.

## 11. INDEMNITIES AND LIABILITY

11.1 **Indemnities.** The License Agreement will contain mutual indemnities in customary form. Magos will indemnify Traiber against third-party claims that the Licensed Software infringes or misappropriates third-party intellectual property rights. Magos will provide customary mitigation remedies if a claim arises. Traiber will indemnify Magos against third-party claims relating to materials Traiber contributes and to Traiber's distribution of the Licensed Software in breach of the license restrictions. The parties will negotiate the scope of each indemnity and its exceptions in the License Agreement.

11.2 **Liability Cap.** Each party's aggregate liability will be capped at the fees paid or payable in the 12 months preceding the claim. Neither party will be liable for indirect or consequential damages.

11.3 **Exclusions.** The parties will negotiate customary exclusions from the cap and from the exclusion of indirect damages in the License Agreement.

11.4 **Insurance.** Each party will maintain commercial general liability insurance. Magos will also maintain technology errors and omissions and cyber liability insurance. The limits will be agreed in the License Agreement.

## 12. TERM AND TERMINATION

12.1 **Initial Term.** The License Agreement will have an initial term of five years from its effective date.

12.2 **Renewal.** After the initial term, the License Agreement will renew automatically for successive one-year renewal terms unless either party gives at least one hundred eighty (180) days' notice of non-renewal.

12.3 **Termination.** Either party may terminate for uncured material breach or for the other party's insolvency. Traiber will also have the termination rights described in Sections 8.2 and 10.1.

12.4 **Wind-Down and Continuing Rights.** End-customer sublicenses for units shipped before termination will survive. Except where Magos terminates for Traiber's uncured breach, Traiber will have a twelve (12) month wind-down period after termination or expiration. During that period, Traiber may continue to ship units using existing inventory and orders, and Magos will continue to support units in the field.

12.5 **Bankruptcy Protection.** The License Agreement will confirm that the licenses are licenses of intellectual property for purposes of Section 365(n) of the United States Bankruptcy Code.

## 13. GOVERNING LAW AND DISPUTES

13.1 **Governing Law.** The Definitive Agreements will be governed by the laws of the State of Delaware.

13.2 **Disputes.** The Definitive Agreements will provide for escalation of disputes to program managers and then to executive officers before litigation. Litigation will take place in the state and federal courts located in New Castle County, Delaware, with each party able to seek injunctive relief.

## 14. CONDITIONS AND NEXT STEPS

14.1 **Conditions.** Entry into the Definitive Agreements is subject to each of the following:
- completion of Traiber's technical due diligence on the Licensed Software, including a code-security review and a supplier quality audit at Magos's Wilmington facility;
- completion of Magos's review of Traiber's controller hardware documentation for the in-scope platforms;
- negotiation and execution of the Definitive Agreements on terms satisfactory to each party; and
- internal approvals of each party, including approval by Traiber's board of directors.

14.2 **Due Diligence Access.** Magos will make available, under the Mutual Nondisclosure Agreement, the information reasonably requested for Traiber's technical due diligence. This will include:
- architecture documentation;
- a current software bill of materials;
- its most recent independent penetration test summary;
- its quality management system documentation; and
- its security certification or audit report.

14.3 **Indicative Timeline.**

| Activity | Target date |
|---|---|
| Signing of this Term Sheet | April 17, 2026 |
| Delivery of first drafts of the Definitive Agreements | May 8, 2026 |
| Completion of technical due diligence and supplier quality audit | May 22, 2026 |
| Negotiation of Definitive Agreements | May and June 2026 |
| Signing of Definitive Agreements | Late June 2026 |
| Effective date of License Agreement | July 1, 2026 |

## 15. BINDING PROVISIONS

15.1 **Binding Effect.** Only this Section 15 and Sections 1.3, 14.2 and 16 are binding on the parties. All other provisions of this Term Sheet are non-binding statements of intent.

15.2 **Confidentiality.** The existence and terms of this Term Sheet, and all information exchanged in connection with it, are confidential. They are subject to the Mutual Nondisclosure Agreement between the parties. Neither party will make a public announcement concerning the proposed transaction without the other party's prior written consent, except as required by law.

15.3 **Expenses.** Each party will bear its own costs and expenses in connection with this Term Sheet, due diligence and the negotiation of the Definitive Agreements, whether or not the Definitive Agreements are signed.

15.4 **Exclusive Negotiation.** From the date of this Term Sheet until June 30, 2026, Traiber will not negotiate with any third party for the license of thermal-control software for its coolant distribution units sold in the United States and Canada. This period may be extended by written agreement.

15.5 **Termination of Discussions.** Either party may end discussions at any time by written notice to the other, without liability. Sections 15.2, 15.3 and 16 survive any such notice.

15.6 **Governing Law.** This Term Sheet is governed by the laws of the State of Delaware, without regard to its conflict of laws principles.

## 16. GENERAL

16.1 **No Obligation to Transact.** Neither party is obliged to enter into the Definitive Agreements. Neither party will have any liability to the other for failing to do so, except for breach of the binding provisions identified in Section 15.1.

16.2 **No Reliance.** Each party acknowledges that the commercial information in this Term Sheet is indicative only. Neither party may rely on any non-binding provision as a commitment by the other party.

16.3 **Notices.** Notices under the binding provisions of this Term Sheet must be in writing and sent by email to the legal contacts of each party, with a copy by courier, at the following addresses:

Magos Controls, Inc.
2200 Meridian Park Drive, Suite 400
Wilmington, Delaware 19801
Attention: General Counsel
Email: legal@magoscontrols.com

Traiber Liquid Cooling Systems, Inc.
1475 Foundry Row
Allentown, Pennsylvania 18102
Attention: Chief Legal Officer
Email: legalnotices@traiber.com

16.4 **Amendment.** This Term Sheet may be amended only in writing signed by authorized representatives of both parties.

16.5 **Counterparts.** This Term Sheet may be signed in counterparts and by electronic signature. Each counterpart is deemed an original, and all counterparts together constitute one instrument.

---

## SIGNATURES

Acknowledged and agreed as of the Term Sheet Date, subject to Section 15.1.

**MAGOS CONTROLS, INC.**

By: ______________________________
Name: Daniel R. Ostrander
Title: Chief Executive Officer
Date: April 17, 2026

**TRAIBER LIQUID COOLING SYSTEMS, INC.**

By: ______________________________
Name: Helena V. Marcotte
Title: President and Chief Executive Officer
Date: April 17, 2026