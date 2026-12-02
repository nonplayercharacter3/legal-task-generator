# FIRST AMENDMENT TO SOFTWARE LICENSE AGREEMENT

This First Amendment to Software License Agreement (this "**Amendment**") is entered into as of August 1, 2026 (the "**Amendment Effective Date**") by and between:

**Keireirt Software, Inc.**, a Delaware corporation with its principal place of business at 410 Harbor Point Boulevard, Suite 700, Stamford, Connecticut 06902 ("**Licensor**"); and

**Drosur Event Rentals, LLC**, a Delaware limited liability company with its principal place of business at 88 Industrial Park Drive, Albany, New York 12205 ("**Licensee**").

Licensor and Licensee are each referred to in this Amendment as a "**Party**" and together as the "**Parties**."

## RECITALS

A. Licensor and Licensee are parties to a Software License Agreement dated March 1, 2026 (the "**Agreement**"), under which Licensor licenses its RentalOps platform to Licensee. Licensor and Licensee also executed Order Form No. 1, Order Form Number KSI-OF-2026-0147, dated March 1, 2026 (the "**Order Form**").

B. Under the Order Form, Licensee licenses the Inventory Tracking, Delivery Scheduling and Booking Portal modules of the Software. Section 1.6 of the Order Form provides that payment processing functionality is not licensed under the Order Form and may be added by a further Order Form or by an Amendment.

C. Licensee wishes to add Licensor's RentalOps Payments module so that Licensee can accept card and ACH payments for rental orders, deposits and balances through the Booking Portal and at its depots. Licensor is willing to provide that module.

D. The Parties wish to add the Payments Module to the Software, set out the related fees and operational terms, and make certain other amendments to the Agreement, in each case on the terms of this Amendment and in accordance with Section 15.6 of the Agreement.

In consideration of the mutual covenants in this Amendment, the Parties agree as follows.

## 1. DEFINITIONS AND INTERPRETATION

1.1 **Defined Terms.** Capitalized terms used but not defined in this Amendment have the meanings given to them in the Agreement.

1.2 **Additional Definitions.** Section 1 of the Agreement is amended by adding the following definitions immediately after Section 1.17:

> 1.18 "**Card Network**" means Visa, Mastercard, American Express, Discover and any other payment card network or association whose cards are accepted through the Payments Module, and, for ACH transactions, the National Automated Clearing House Association (Nacha).
>
> 1.19 "**End Customer**" means any customer or prospective customer of Licensee that uses the Booking Portal to view inventory, request a quote or place or manage a rental order with Licensee, or that makes a payment to Licensee through the Payments Module.
>
> 1.20 "**Payment Processor**" means the third-party payment processor and its sponsoring acquiring bank designated by Licensor from time to time to process Payment Transactions through the Payments Module, as identified in the Payments Module Schedule.
>
> 1.21 "**Payment Transaction**" means any card, digital wallet or ACH payment, authorization, capture, refund, reversal, void or chargeback initiated, submitted or processed through the Payments Module.
>
> 1.22 "**Payments Module**" means Licensor's RentalOps Payments module, product code RO-PAY-200, as described in Section 2 of the First Amendment to this Agreement and in the Documentation.
>
> 1.23 "**PCI DSS**" means the Payment Card Industry Data Security Standard issued by the PCI Security Standards Council, as amended or replaced from time to time.

1.3 **Interpretation.** References in this Amendment to Sections are to sections of this Amendment unless they refer expressly to the Agreement or the Order Form. Section 15.14 of the Agreement applies to this Amendment as if set out in full.

## 2. PAYMENTS MODULE

2.1 **Addition of Module.** From the Amendment Effective Date, the Payments Module is a module of the Software licensed to Licensee under the Agreement, and the table in Section 1.1 of the Order Form is supplemented by adding the following row:

| Module | Product Code | Description |
|---|---|---|
| Payments | RO-PAY-200 | Integrated payment acceptance for rental orders. Covers card and digital wallet payments and ACH debits through the Booking Portal; card-present payments at depot counters through supported payment terminals; deposits, progress payments and final balances; refunds and damage-waiver adjustments; and daily settlement and reconciliation reports. |

2.2 **Functionality.** The Payments Module enables Licensee to:

(a) accept card and digital wallet payments, and ACH debits, from End Customers at checkout in the Booking Portal, including deposits at the time of order and balances before delivery;

(b) send payment links to End Customers by email for quotes accepted outside the Booking Portal;

(c) accept card-present payments at Licensee's depot counters through payment terminals supported by the Documentation;

(d) store tokenized payment credentials, with the End Customer's consent, for later charges such as final balances, late-return fees and damage charges, in accordance with the rental terms Licensee presents to End Customers;

(e) issue full or partial refunds and record adjustments against the related rental order;

(f) view the status of each Payment Transaction from the related order record in the Inventory Tracking and Delivery Scheduling modules; and

(g) generate daily settlement reports, deposit reports and chargeback reports for reconciliation with Licensee's bank records and for export through the accounting export integration described in Section 8.1 of the Order Form.

2.3 **Payment Processor.** Payment Transactions are processed by the Payment Processor. Licensor is not a bank, money transmitter or payment processor and does not hold or receive Licensee's funds. Settlement funds are paid by the Payment Processor directly to the bank account Licensee designates in its sub-merchant application. Licensor's role is to provide the software, integration and reporting functions of the Payments Module.

2.4 **Sub-Merchant Application.** To use the Payments Module, Licensee shall complete the Payment Processor's sub-merchant application and enter into the Payment Processor's merchant terms (the "**Merchant Terms**"). The Payment Processor may approve or decline the application, and may require additional information about Licensee, its principals and its business, in accordance with its underwriting standards and applicable law. Licensee's use of the Payment Processor's services is governed by the Merchant Terms, as provided in Section 5.4 of the Agreement.

2.5 **Payments Module Schedule.** The name of the Payment Processor, the supported Card Networks, the supported payment terminals and the settlement timing applicable to Licensee are set out in Schedule 1 to this Amendment (the "**Payments Module Schedule**"). Licensor may update the Payments Module Schedule by written notice to Licensee to reflect a change made by the Payment Processor or a Card Network. If Licensor proposes to designate a different Payment Processor, Licensor shall give Licensee at least 90 days' prior written notice and shall provide reasonable assistance, at no additional charge, with Licensee's application to the new Payment Processor and the migration of tokenized payment credentials.

2.6 **Support and Service Levels.** The Payments Module is part of the Software for the purposes of the Support Services and Exhibit A to the Agreement. For the purposes of the severity levels in Section A.4 of Exhibit A, the ability to authorize and capture Payment Transactions through the Booking Portal is a core function of order processing. Exhibit A does not apply to any outage or failure of the Payment Processor's systems or of any Card Network, but Licensor shall notify Licensee promptly of any such outage of which it becomes aware and shall coordinate with the Payment Processor toward its resolution.

2.7 **Documentation.** Licensor shall make the Documentation for the Payments Module available to Licensee before the start of the implementation services described in Section 5, and shall update it in accordance with Section A.8 of Exhibit A to the Agreement when an Update changes the user interface or workflows of the Payments Module or the layout of its settlement reports.

## 3. INDEMNIFICATION FOR PAYMENT TRANSACTIONS

3.1 **New Section 9.3.** Section 9 of the Agreement is amended by inserting the following new Section 9.3 immediately after Section 9.2:

> 9.3 **Indemnification for Payment Transactions.** Licensee shall defend Licensor and its Affiliates, and their respective officers, directors and employees, against any claim, demand, suit, proceeding, assessment or audit brought or imposed by any End Customer, Card Network, Payment Processor, acquiring bank, governmental authority or other third party arising out of or relating to any Payment Transaction processed through the Payments Module for any End Customer of Licensee, and shall indemnify and hold them harmless against all resulting losses, damages, chargebacks, refunds, reversals, returned items, fines, penalties, assessments, fees, costs and expenses (including reasonable attorneys' fees), including card network fines and penalties, non-compliance assessments, excessive chargeback program fees and any amounts the Payment Processor recovers or seeks to recover from Licensor in respect of Licensee's Payment Transactions. Licensee's obligations under this Section 9.3 apply whether the claim arises from Licensee's rental terms, refund or cancellation practices, disputes with End Customers, fraud, unauthorized transactions, Licensee's failure to comply with the Merchant Terms, the rules of any Card Network or PCI DSS, or otherwise, except to the extent that the claim is finally determined to have been caused by Licensor's breach of Section 5.6(c) of this Agreement.

3.2 **Procedure.** Section 9.4 of the Agreement applies to claims under the new Section 9.3 inserted by Section 3.1 of this Amendment.

## 4. ASSIGNMENT

4.1 **Replacement of Section 14.1.** Section 14.1 of the Agreement is deleted and replaced with the following:

> 14.1 **Assignment.** Licensee may not assign, delegate or otherwise transfer this Agreement or any of its rights or obligations under it, whether by operation of law, merger or otherwise, without the prior written consent of Licensor. Any purported assignment, delegation or transfer in violation of this Section 14.1 is void.

## 5. PAYMENTS MODULE OPERATIONAL TERMS

5.1 **New Section 5.6.** Section 5 of the Agreement is amended by inserting the following new Section 5.6 immediately after Section 5.5:

> 5.6 **Payments Module.**
>
> (a) **Licensee Responsibilities.** Licensee shall (i) comply with the Merchant Terms and the rules of each Card Network applicable to its acceptance of Payment Transactions; (ii) present to End Customers, before any Payment Transaction is submitted, the rental, deposit, refund, cancellation and damage charge terms that apply to the related order, and obtain the End Customer's acknowledgment of those terms through the Booking Portal or otherwise; (iii) obtain each End Customer's authorization for stored-credential and later charges in the form the Documentation and the Card Network rules require; (iv) respond to chargeback and retrieval requests within the time periods stated in the Merchant Terms; and (v) maintain its own compliance with PCI DSS for its depot environments and payment terminals, including by completing any self-assessment questionnaire the Payment Processor requires.
>
> (b) **Restricted Uses.** Licensee shall use the Payments Module only to accept payments from End Customers for rental orders, deposits, related services and charges arising from Licensee's rental business. Licensee shall not use the Payments Module to process payments on behalf of any other merchant or for any business other than Licensee's rental business.
>
> (c) **Licensor Responsibilities.** Licensor shall (i) maintain compliance with PCI DSS as a service provider for the portions of the Payments Module hosted by Licensor; (ii) provide Licensee, on request and not more than once in each contract year, with a copy of Licensor's current PCI DSS attestation of compliance; (iii) ensure that full card numbers are not stored in Licensee's hosted environment and that card data entered through the Booking Portal is tokenized by the Payment Processor; and (iv) transmit Payment Transaction data to the Payment Processor in accordance with the Payment Processor's published integration specifications.
>
> (d) **Payment Data.** Payment Transaction records, settlement reports and tokenized payment credentials associated with Licensee's End Customers are Licensee Data. Card data held by the Payment Processor is governed by the Merchant Terms.
>
> (e) **Suspension at Processor Request.** If the Payment Processor or a Card Network requires Licensor to suspend Licensee's access to the Payments Module, Licensor may do so without liability to Licensee, provided that Licensor notifies Licensee promptly, provides Licensee with the information it receives about the basis for the suspension, to the extent permitted, and restores access promptly after the Payment Processor or Card Network permits it. Suspension of the Payments Module does not affect Licensee's access to the other modules of the Software.

5.2 **Security Incidents.** A Security Incident under Section 6.4 of the Agreement includes any unauthorized access to, or acquisition, disclosure or loss of, Payment Transaction data or tokenized payment credentials in Licensor's possession or control. Licensor shall cooperate with any forensic investigation required by a Card Network or the Payment Processor in connection with such a Security Incident.

## 6. FEES FOR THE PAYMENTS MODULE

6.1 **Module Subscription Fee.** From the Payments Go-Live Date (as defined in Section 7.3), Licensee shall pay a Payments Module subscription fee of $1,250.00 per month, invoiced monthly in advance under Section 4.2 of the Agreement. The fee for any partial month shall be prorated.

6.2 **Platform Transaction Fees.** In addition, Licensee shall pay Licensor the following platform transaction fees, invoiced monthly in arrears based on the Payment Transactions processed in the preceding calendar month:

| Transaction Type | Platform Fee |
|---|---|
| Card and digital wallet transaction (card-not-present, Booking Portal or payment link) | $0.15 per transaction |
| Card-present transaction (depot terminal) | $0.10 per transaction |
| ACH debit | $0.25 per transaction |
| Refund | No charge |
| Chargeback administration (per chargeback received) | $10.00 |

6.3 **Processing Fees.** Interchange, Card Network assessments, Payment Processor processing fees, chargeback fees charged by the Payment Processor and any reserve or holdback requirements are set by the Payment Processor under the Merchant Terms and are deducted from settlement or charged to Licensee by the Payment Processor directly. They are not Fees payable to Licensor under the Agreement.

6.4 **Payment Terminals.** Licensee shall purchase or lease supported payment terminals for its depot counters from the Payment Processor or an approved reseller listed in the Payments Module Schedule. Licensor shall configure up to six terminals as part of the implementation services described in Section 7. Additional terminals shall be configured at the rates in Section 3.4 of the Order Form.

6.5 **Fee Treatment.** Fees payable under this Section 6 are Fees for all purposes of the Agreement and are subject to Sections 4.5 to 4.7 of the Agreement. Renewal pricing for the Payments Module subscription fee and the platform transaction fees is subject to Section 4.8 of the Agreement.

6.6 **Reporting.** Each monthly invoice for platform transaction fees shall state, for each transaction type in Section 6.2, the number of Payment Transactions processed in the relevant month. Licensee may verify those numbers against the settlement reports generated by the Payments Module and may dispute any amount under Section 4.6 of the Agreement.

## 7. IMPLEMENTATION OF THE PAYMENTS MODULE

7.1 **Implementation Services.** Licensor shall perform the following Professional Services for the Payments Module:

(a) one design workshop with Licensee's finance, sales and customer service leads to confirm deposit rules, balance-due timing, refund workflows and damage charge workflows;

(b) configuration of the Payments Module checkout flow in the Booking Portal, including deposit percentages by order type, stored-credential consent language supplied by Licensee and payment confirmation email templates;

(c) configuration of payment links for quotes accepted outside the Booking Portal;

(d) configuration of up to six payment terminals at Licensee's Albany, Hartford and Worcester depot counters;

(e) configuration of daily settlement, deposit and chargeback reports and their export through the accounting export integration;

(f) coordination with the Payment Processor on Licensee's sub-merchant onboarding and test credentials;

(g) support for Licensee's testing of Payment Transactions in the sandbox environment for up to five business days; and

(h) one remote half-day training session for finance staff and one remote half-day training session for sales and customer service staff.

7.2 **Implementation Fee.** Licensee shall pay a fixed implementation fee of $18,000.00 for the Professional Services in Section 7.1, invoiced as follows:

| Milestone | Percentage | Amount |
|---|---|---|
| Signature of this Amendment | 50% | $9,000.00 |
| Payments Go-Live Date | 50% | $9,000.00 |
| **Total** | **100%** | **$18,000.00** |

7.3 **Phased Rollout.** The Parties intend to roll out the Payments Module in phases:

| Phase | Target Timing | Description |
|---|---|---|
| Design and configuration | August 2026 | Design workshop; checkout, payment link and report configuration; sub-merchant onboarding |
| Sandbox testing | Early September 2026 | Test Payment Transactions in the sandbox environment |
| Booking Portal payments | September 2026 | Card, digital wallet and ACH payments through the Booking Portal and payment links |
| Depot terminals | October 2026 | Card-present payments at the Albany, Hartford and Worcester depot counters |

The "**Payments Go-Live Date**" is the date on which Licensee first processes a live Payment Transaction through the Booking Portal. The timeline above is a target, and Section 3.2 of the Agreement and Section 5.3 of the Order Form apply to any adjustment.

7.4 **Acceptance.** Section 4.5 of the Order Form applies to the milestones in Section 7.2, with the design document produced under Section 7.1(a) serving as the configuration design document for the Payments Module.

7.5 **Licensee Cooperation.** Licensee shall complete its sub-merchant application promptly after the Amendment Effective Date, shall supply its deposit, refund and stored-credential terms in final form before configuration under Section 7.1(b) begins, and shall procure its payment terminals in time for the depot terminal phase. Section 3.2 of the Agreement applies to any delay caused by Licensee.

## 8. INSURANCE

8.1 **Cyber Coverage.** Licensor confirms that the technology errors and omissions insurance it maintains under Section 13.1(b) of the Agreement, including cyber and network security liability coverage, extends to Licensor's provision of the Payments Module. Upon Licensee's request, Licensor shall provide a certificate of insurance confirming that coverage in accordance with Section 13.2 of the Agreement.

## 9. CONFORMING CHANGES

9.1 **Survival.** Section 12.9 of the Agreement is amended by inserting "5.6(d)," immediately after "5.3,".

9.2 **Return of Payment Data.** On expiration or termination of the Agreement, Licensor shall, at Licensee's request and to the extent the Payment Processor's systems permit, cooperate with Licensee and Licensee's successor provider to arrange the transfer of tokenized payment credentials held by the Payment Processor, subject to the Merchant Terms and applicable Card Network rules. Any such cooperation that goes beyond the export of Licensee Data under Section 6.7 of the Agreement is transition assistance under Section 12.8 of the Agreement.

9.3 **Order Form Reference.** References in the Order Form to the modules licensed under it include the Payments Module from the Amendment Effective Date. The subscription period of the Order Form applies to the Payments Module, which is coterminous with the Order Form.

## 10. REPRESENTATIONS

10.1 **Authority.** Each Party represents and warrants to the other that it has full power and authority to enter into and perform this Amendment, and that this Amendment has been duly authorized, executed and delivered by it.

10.2 **Payments Module Warranty.** The warranties in Sections 8.2 to 8.4 of the Agreement apply to the Payments Module as part of the Software. Licensor does not warrant the availability or performance of the Payment Processor's services or of any Card Network.

## 11. GENERAL

11.1 **Effect of Amendment.** Except as expressly amended by this Amendment, the Agreement and the Order Form remain unchanged and in full force and effect. From the Amendment Effective Date, each reference in the Agreement to "this Agreement," and each reference in the Order Form to "the Agreement," means the Agreement as amended by this Amendment.

11.2 **Amendment under Section 15.6.** This Amendment refers to the Agreement and is signed by authorized representatives of both Parties, and is an Amendment for all purposes of the Agreement.

11.3 **Governing Law and Jurisdiction.** This Amendment is governed by the laws of the State of New York, without regard to its conflict-of-laws rules. Sections 15.2 and 15.3 of the Agreement apply to any dispute arising out of or relating to this Amendment.

11.4 **Confidentiality.** The terms of this Amendment, including the fees in Section 6, are Licensor's Confidential Information under Section 11.1 of the Agreement, and the Payments Module Schedule is Licensor's Confidential Information to the extent it describes Licensor's arrangements with the Payment Processor.

11.5 **Notices.** Notices under this Amendment shall be given in accordance with Section 15.7 of the Agreement. Operational communications relating to the Payments Module may be given by email to the finance contact identified in the Payments Module Schedule.

11.6 **Counterparts; Electronic Signatures.** This Amendment may be executed in counterparts, each of which is deemed an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and recognized e-signature platforms, are effective as original signatures.

11.7 **Headings.** Section headings in this Amendment are for convenience only and do not affect interpretation.

## SCHEDULE 1 — PAYMENTS MODULE SCHEDULE

S.1 **Payment Processor.** Hollerith Merchant Services, LLC, acting with its sponsoring acquiring bank, Tidewater Commercial Bank, N.A.

S.2 **Supported Card Networks and Payment Methods.** Visa, Mastercard, American Express and Discover credit and debit cards; Apple Pay and Google Pay digital wallets for card-not-present transactions through the Booking Portal and payment links; and ACH debits from United States checking and savings accounts.

S.3 **Supported Payment Terminals.** The countertop and mobile terminal models listed in the Payments Module section of the Documentation. Terminals may be purchased or leased from the Payment Processor or from the approved reseller identified in the Documentation.

S.4 **Settlement Timing.** Card and digital wallet transactions captured before 8:00 p.m. Eastern Time on a business day are settled to Licensee's designated bank account on the next business day. ACH debits are settled on the second business day after submission. Settlement timing may change in accordance with the Merchant Terms.

S.5 **Settlement Reports.** Daily settlement reports are available in the Payments Module by 7:00 a.m. Eastern Time on each business day and show, for each Payment Transaction, the related rental order number, End Customer name, transaction type, gross amount, processing fees deducted by the Payment Processor and net amount settled.

S.6 **Chargeback Notifications.** Chargeback and retrieval notices received from the Payment Processor are displayed in the Payments Module within one business day after Licensor receives them, linked to the related rental order, together with the response deadline stated by the Payment Processor.

S.7 **Licensee Finance Contact.** Renata Obuya, Finance Systems Analyst, or such other person as Licensee designates by notice to Licensor's Customer Success team.

*[Signature page follows.]*

## SIGNATURE PAGE

IN WITNESS WHEREOF, the Parties have caused this First Amendment to Software License Agreement to be executed by their duly authorized representatives as of the Amendment Effective Date.

**KEIREIRT SOFTWARE, INC.**

By: ______________________________
Name: Marisol Tervandt
Title: Chief Revenue Officer
Date: August 1, 2026

**DROSUR EVENT RENTALS, LLC**

By: ______________________________
Name: Gerald Oyelaran-Pike
Title: Chief Executive Officer
Date: August 1, 2026