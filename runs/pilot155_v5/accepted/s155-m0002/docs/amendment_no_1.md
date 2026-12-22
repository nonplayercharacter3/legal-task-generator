# AMENDMENT NO. 1 TO SOFTWARE LICENSE AGREEMENT

This Amendment No. 1 to Software License Agreement (this "**Amendment**") is entered into as of September 8, 2025 (the "**Amendment Effective Date**") by and between:

**Kaidurt Systems, Inc.**, a Delaware corporation with its principal place of business at 1801 Westlake Avenue North, Suite 600, Seattle, Washington 98109 ("**Licensor**"); and

**Steiton Hospitality Group, LLC**, a Delaware limited liability company with its principal place of business at 410 Park Avenue South, 14th Floor, New York, New York 10016 ("**Licensee**").

Licensor and Licensee are each referred to as a "**Party**" and together as the "**Parties**."

## RECITALS

A. Licensor and Licensee are parties to a Software License Agreement dated as of March 2, 2025 (the "**Agreement**"), under which Licensor licenses to Licensee the Kaidurt Concierge PMS (property management and direct-booking engine modules) and performs related implementation, hosting, support and maintenance services.

B. The Go-Live Date under the Agreement occurred on June 16, 2025.

C. Licensor offers an optional guest messaging module that operates with the Licensed Software, and Licensee wishes to license that module for use at the Licensed Properties.

D. Under Section 19.14 of the Agreement, the Agreement may be amended only by an Amendment. The Parties wish to amend the Agreement on the terms of this Amendment.

NOW, THEREFORE, in consideration of the mutual covenants in this Amendment and other good and valuable consideration, the receipt and sufficiency of which are acknowledged, the Parties agree as follows:

## 1. DEFINITIONS AND INTERPRETATION

1.1 **Defined Terms.** Capitalized terms used but not defined in this Amendment have the meanings given to them in the Agreement. In this Amendment, the following capitalized terms have the meanings set out below:

"**Channel Provider**" means a third-party provider of a messaging channel through which the Messaging Module sends or receives Guest Messages, including SMS and MMS aggregators, mobile carriers, email delivery providers and over-the-top messaging platforms.

"**Guest Message**" means any text, image, attachment or other content sent to or received from a guest or prospective guest of a Licensed Property through the Messaging Module, together with associated metadata such as sender and recipient identifiers, timestamps and delivery status.

"**Message Volume Allowance**" means the number of outbound Guest Messages per Licensed Property per calendar month included in the Messaging Module Fee, as set out in Section 5.2.

"**Messaging Implementation Services**" means the configuration, integration, template-building and training services described in Section 4 and Schedule A.

"**Messaging Module**" means Licensor's Kaidurt Concierge Messaging module, a hosted application that enables Licensee and its Authorized Users to send, receive, automate and manage two-way communications with guests across the channels identified in the Messaging Documentation, including pre-arrival, in-stay and post-departure messaging, automated responses based on reservation data held in the Licensed Software, and a unified staff inbox, together with all Updates to that module.

"**Messaging Module Fee**" means the fees for the Messaging Module set out in Section 5.

"**Messaging Documentation**" means the user guides, administrator guides, technical specifications and release notes for the Messaging Module that Licensor makes available to Licensee, as updated by Licensor from time to time.

"**Messaging Go-Live Date**" means the date on which the Messaging Module is accepted for production use at the Licensed Properties under Section 4.4.

1.2 **Interpretation.** Section 1.2 of the Agreement applies to this Amendment as if set out in full, with references to "this Agreement" read as references to this Amendment where the context requires.

1.3 **References to the Agreement.** From the Amendment Effective Date, each reference in the Agreement to "this Agreement" and each reference in the SOW, the Quality Agreement or the DPA to the Agreement means the Agreement as amended by this Amendment.

## 2. LICENSE TO THE MESSAGING MODULE

2.1 **New Section 2.8.** The Agreement is amended by inserting the following new Section 2.8 immediately after Section 2.7:

> "2.8 **Messaging Module.** Subject to the terms of this Agreement and payment of the applicable Fees, Licensor grants to Licensee, for the Term, a non-exclusive, non-transferable (except as permitted under Section 17), non-sublicensable right and license for Authorized Users to access and use the Messaging Module (as defined in Amendment No. 1) and the related Messaging Documentation solely for the internal business operations of the Licensed Properties, including communicating with guests and prospective guests of the Licensed Properties. Sections 2.2 through 2.7, Section 3.1, Section 3.2, Section 3.3 and Section 3.5 apply to the Messaging Module and the Messaging Documentation as they apply to the Licensed Software and the Documentation."

2.2 **Hosted Delivery.** Licensor shall make the Messaging Module available on a hosted basis from the same data center environment used to provide the Licensed Software in accordance with Section 8.1 of the Agreement. The Messaging Module shall be accessible to Authorized Users through the same user interface and single sign-on credentials as the Licensed Software.

2.3 **Integration with the Licensed Software.** Licensor shall integrate the Messaging Module with the Licensed Software so that reservation, guest profile and folio data held in the Licensed Software is available to the Messaging Module for the purpose of personalizing and automating Guest Messages, and so that Guest Message history is visible from the guest profile within the Licensed Software. Licensor shall maintain that integration for the Term at no additional charge.

2.4 **Authorized Users.** Licensee may designate any Authorized User as a user of the Messaging Module. There is no separate per-user charge for the Messaging Module.

2.5 **Additional Licensed Properties.** If the Parties add a hotel property to the Licensed Properties by written agreement in accordance with the definition of Licensed Properties in Section 1.1 of the Agreement, Licensee may elect in that written agreement whether to enable the Messaging Module at that property. The Messaging Module Fee for any added property shall be the per-property rate in Section 5.1, prorated for any partial year.

## 3. CHANNEL PROVIDERS AND MESSAGING COMPLIANCE

3.1 **Channel Providers.** Licensor shall procure and maintain, at its own cost except as stated in Section 5.3, the arrangements with Channel Providers necessary to deliver Guest Messages through the channels identified in the Messaging Documentation. Licensor is responsible for the performance of each Channel Provider it engages as if the Channel Provider were Licensor's subcontractor under Section 4.5 of the Agreement. Any Channel Provider that processes Personal Data is a subprocessor and its engagement is governed by the DPA.

3.2 **Licensee-Supplied Channels.** Licensee may elect to connect its own accounts with an over-the-top messaging platform or email delivery provider to the Messaging Module through the application programming interfaces described in the Messaging Documentation. Licensee is responsible for its own agreement with any such provider and for any fees it charges Licensee directly. Licensor shall provide reasonable assistance with the connection as part of the Messaging Implementation Services.

3.3 **Sender Registration.** Licensor shall assist Licensee in registering sender identities, short codes, toll-free numbers and ten-digit long codes for each Licensed Property with the applicable carriers and registries, and shall maintain those registrations in good standing for the Term. Licensee shall provide accurate business information required for registration and shall notify Licensor promptly of any change to that information.

3.4 **Consent and Opt-Out.** Licensee is responsible for obtaining any consents from guests required under applicable law for the sending of Guest Messages, consistent with Section 9.6 of the Agreement. Licensor shall configure the Messaging Module to: (a) record the date, time and method of each consent captured through the Licensed Software or the Messaging Module; (b) process opt-out requests received through any supported channel automatically and without undue delay; (c) suppress further marketing Guest Messages to any recipient who has opted out; and (d) enforce quiet hours configured by Licensee for each Licensed Property based on the recipient's local time zone.

3.5 **Message Content.** Licensee is responsible for the content of Guest Messages and message templates created by or on behalf of Licensee, other than content supplied by Licensor as standard templates. Licensor shall ensure that standard templates it supplies comply with the content requirements of the Channel Providers as published at the time the template is supplied.

3.6 **Channel Provider Changes.** If a Channel Provider changes its technical requirements, content rules or pricing in a way that materially affects the Messaging Module, Licensor shall notify Licensee in writing as soon as reasonably practicable and shall work with Licensee in good faith to implement any required changes with minimal disruption to the Licensed Properties.

## 4. MESSAGING IMPLEMENTATION SERVICES AND ACCEPTANCE

4.1 **Implementation.** Licensor shall perform the Messaging Implementation Services described in Schedule A in accordance with the timeline in Schedule A. The Messaging Implementation Services are Services for all purposes of the Agreement, and Sections 4.3 through 4.6 of the Agreement apply to them.

4.2 **Change Requests.** Changes to the Messaging Implementation Services are subject to the change request procedure in Section 4.2 of the Agreement.

4.3 **Training.** As part of the Messaging Implementation Services, Licensor shall provide: (a) two (2) remote train-the-trainer sessions of up to three (3) hours each for Licensee's designated property trainers; (b) one (1) remote administrator session of up to two (2) hours for Licensee's central reservations and guest experience team; and (c) access to Licensor's online training library for the Messaging Module for all Authorized Users for the Term.

4.4 **Acceptance.** The acceptance procedure in Sections 5.1 and 5.2 of the Agreement applies to the Messaging Module, using the acceptance criteria set out in Schedule A in place of the acceptance criteria in the SOW, except that the refund right in the last sentence of Section 5.2 of the Agreement applies to the Messaging Implementation Fee rather than to implementation Fees under the SOW. When the Messaging Module materially conforms to those acceptance criteria, the Parties shall sign a written acceptance confirmation recording the Messaging Go-Live Date. Acceptance of the Messaging Module does not affect the Go-Live Date under the Agreement.

## 5. FEES

5.1 **Messaging Module Fee.** In consideration of the license to the Messaging Module, Licensee shall pay Licensor an annual subscription fee of $4,500 per Licensed Property on which the Messaging Module is enabled. On the Amendment Effective Date, the Messaging Module is to be enabled on the twelve (12) Licensed Properties identified in the SOW, giving an annual Messaging Module Fee of $54,000. The Messaging Module Fee is in addition to, and does not change, the subscription fees set out in the SOW.

5.2 **Message Volume Allowance.** The Messaging Module Fee includes up to seven thousand five hundred (7,500) outbound Guest Messages per Licensed Property per calendar month, pooled across all Licensed Properties on which the Messaging Module is enabled. Inbound Guest Messages and email Guest Messages do not count toward the Message Volume Allowance.

5.3 **Overage.** If outbound SMS and MMS Guest Messages across all enabled Licensed Properties exceed the pooled Message Volume Allowance in any calendar month, Licensor may invoice Licensee for the excess at the rate of $0.012 per SMS segment and $0.025 per MMS message. Licensor shall provide Licensee with monthly message volume reports through the administrator console and shall notify Licensee by email when pooled usage in a calendar month reaches eighty percent (80%) of the Message Volume Allowance.

5.4 **Messaging Implementation Fee.** Licensee shall pay Licensor a one-time fee of $18,500 for the Messaging Implementation Services (the "**Messaging Implementation Fee**"), invoiced fifty percent (50%) on the Amendment Effective Date and fifty percent (50%) on the Messaging Go-Live Date.

5.5 **Invoicing.** The Messaging Module Fee commences on the Messaging Go-Live Date. Licensor shall invoice the first Messaging Module Fee on the Messaging Go-Live Date, prorated from the Messaging Go-Live Date to the next anniversary of the Go-Live Date, and thereafter annually in advance together with the subscription fees under the SOW. Overage charges under Section 5.3 shall be invoiced monthly in arrears.

5.6 **Application of the Agreement.** The Messaging Module Fee, overage charges and the Messaging Implementation Fee are Fees for all purposes of the Agreement, and Sections 6.2 through 6.7 of the Agreement apply to them.

5.7 **Fees on Renewal.** The Messaging Module Fee for any Renewal Term shall be determined in the same manner as the other Fees for that Renewal Term under Section 14.3 of the Agreement, and Licensor's written statement under Section 14.3 of the Agreement shall separately identify the Messaging Module Fee.

## 6. SERVICE LEVELS AND SUPPORT

6.1 **Service Levels.** The Messaging Module forms part of the hosted service to which the availability commitments, support priority classifications, response and resolution times, planned maintenance terms and service credit terms of the Quality Agreement apply. Availability of the Messaging Module shall be measured together with the Licensed Software, and any period during which the staff inbox or the automated messaging function of the Messaging Module is unavailable to all Authorized Users at a Licensed Property shall count as unavailability for that measurement.

6.2 **Channel Delivery.** A failure of delivery of Guest Messages caused solely by a Channel Provider that Licensee engaged directly under Section 3.2, or by a recipient's carrier or device, does not count as unavailability of the Messaging Module. Licensor shall nonetheless notify Licensee through its status page of any known Channel Provider outage affecting delivery of Guest Messages.

6.3 **Support.** Section 7.2 of the Agreement applies to support requests relating to the Messaging Module. Licensor's help desk personnel shall be trained on the Messaging Module before the Messaging Go-Live Date.

6.4 **Updates.** Sections 2.3 and 7.4 of the Agreement apply to Updates to the Messaging Module.

## 7. DATA PROTECTION AND SECURITY

7.1 **Licensee Data.** Guest Messages and all other data, content and information submitted to, collected by or generated through the Messaging Module by or on behalf of Licensee, its Authorized Users or its guests are Licensee Data for all purposes of the Agreement.

7.2 **Security.** Licensor's obligations under Sections 8.2, 8.4 and 8.5 of the Agreement extend to the systems used to provide the Messaging Module. Licensor shall not permit payment cardholder data to be entered into or transmitted through the Messaging Module, and shall configure the Messaging Module to detect and mask strings in Guest Messages that match the format of primary account numbers.

7.3 **DPA.** The processing of Personal Data through the Messaging Module is subject to the DPA. Licensor shall update the description of processing and the list of subprocessors maintained under the DPA to reflect the Messaging Module and the Channel Providers before the Messaging Go-Live Date, and the engagement of any Channel Provider as a subprocessor is subject to the subprocessor terms of the DPA.

7.4 **Retention.** Licensee may configure the period for which Guest Messages are retained in the Messaging Module, subject to a minimum of thirty (30) days and a maximum of the Term. Licensor shall delete Guest Messages at the end of the configured retention period and, on expiration or termination of the Agreement, in accordance with Section 16.3 of the Agreement and the DPA.

7.5 **Export.** Licensee may export Guest Messages and consent records at any time during the Term in the standard export formats described in the Messaging Documentation, and Section 9.5 of the Agreement applies to that export.

## 8. WARRANTIES

8.1 **Messaging Module Warranty.** Licensor represents and warrants that the Messaging Module will operate in material conformity with the Messaging Documentation during the Term, and that the Messaging Implementation Services will be performed in a professional and workmanlike manner consistent with generally accepted industry standards.

8.2 **Remedies.** Section 10.3 of the Agreement applies to any breach of the warranty in Section 8.1 of this Amendment, except that if Licensor is unable to correct a material nonconformity in the Messaging Module within sixty (60) days after Licensee's notice, Licensee may terminate the license to the Messaging Module under Section 2.8 of the Agreement by written notice and receive a pro rata refund of any prepaid Messaging Module Fee for the period after the effective date of termination, without terminating the remainder of the Agreement.

8.3 **Disclaimer.** Section 10.4 of the Agreement applies to the Messaging Module, with references to the Licensed Software read as references to the Messaging Module.

## 9. INTELLECTUAL PROPERTY INDEMNITY

9.1 **Coverage.** For purposes of Section 11 of the Agreement, references to the Licensed Software include the Messaging Module.

9.2 **Channel Providers.** The exclusion in Section 11.2(b) of the Agreement does not apply to a combination of the Messaging Module with the services of a Channel Provider engaged by Licensor under Section 3.1 of this Amendment.

## 10. TERM OF MESSAGING MODULE LICENSE

10.1 **Co-Terminous Term.** The license to the Messaging Module commences on the Amendment Effective Date and continues for the remainder of the Term, unless terminated earlier under Section 8.2 of this Amendment or Section 15 of the Agreement. Expiration or termination of the Agreement terminates the license to the Messaging Module at the same time, subject to Section 10.2.

10.2 **Transition.** Section 16.2 of the Agreement applies to the Messaging Module, so that Licensee may elect to continue to receive the Messaging Module during any transition period at the Messaging Module Fee in effect immediately before expiration or termination, prorated for the transition period.

## 11. NOTICES

11.1 **Notices.** Notices under this Amendment shall be given in accordance with Section 18 of the Agreement, to the addresses set out in Section 18.2 of the Agreement.

11.2 **Operational Contacts.** Each Party's project manager for the Messaging Implementation Services is identified in Schedule A. Communications between project managers are operational communications under Section 18.3 of the Agreement.

## 12. GENERAL

12.1 **Effect of Amendment.** Except as expressly amended by this Amendment, the Agreement remains unchanged and in full force and effect, and the Parties ratify and confirm it. This Amendment is an Amendment for purposes of the Agreement.

12.2 **Governing Law and Forum.** Sections 19.1, 19.2 and 19.3 of the Agreement apply to this Amendment and to all claims arising out of or relating to it.

12.3 **Representations.** Each Party represents and warrants that it has full power and authority to enter into and perform this Amendment, and that this Amendment has been duly authorized, executed and delivered by it and constitutes its legal, valid and binding obligation.

12.4 **Confidentiality.** The terms of this Amendment are Confidential Information of both Parties under Section 13 of the Agreement.

12.5 **Severability.** Section 19.13 of the Agreement applies to this Amendment.

12.6 **Counterparts; Electronic Signatures.** This Amendment may be executed in counterparts, each of which is an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and recognized electronic signature platforms, are binding as originals.

## SCHEDULE A – MESSAGING IMPLEMENTATION SERVICES

### A.1 Scope

Licensor shall perform the following Messaging Implementation Services:

(a) **Discovery.** A kickoff workshop of up to two (2) hours with Licensee's guest experience and operations leads to confirm channels, use cases, automated message journeys, brand voice and quiet hours for each Licensed Property.

(b) **Configuration.** Configuration of the Messaging Module for each Licensed Property on which it is enabled, including property profiles, staff inbox routing rules, business hours, quiet hours, auto-responses and escalation rules.

(c) **Integration.** Activation and testing of the integration between the Messaging Module and the Licensed Software described in Section 2.3 of this Amendment, including mapping of reservation status events (booking confirmed, pre-arrival, check-in, check-out and cancellation) to automated message triggers.

(d) **Templates.** Creation of up to twenty-five (25) message templates per brand, built from Licensor's standard templates and adapted to Licensee's brand guidelines, in English and up to two (2) additional languages selected by Licensee.

(e) **Sender Registration.** Completion of the sender registrations described in Section 3.3 of this Amendment for each enabled Licensed Property.

(f) **Training.** The training described in Section 4.3 of this Amendment.

(g) **Hypercare.** Dedicated support from Licensor's implementation team for the fourteen (14) days following the Messaging Go-Live Date.

### A.2 Timeline

| Milestone | Target Date |
|---|---|
| Kickoff workshop | September 22, 2025 |
| Sender registrations submitted | October 3, 2025 |
| Configuration and integration complete | October 24, 2025 |
| Templates approved by Licensee | October 31, 2025 |
| Training complete | November 7, 2025 |
| Messaging Module submitted for acceptance testing | November 10, 2025 |

Target dates assume timely performance of the Licensee responsibilities in Section A.4 and approval of sender registrations by the applicable carriers and registries within their published processing times.

### A.3 Acceptance Criteria

The Messaging Module materially conforms to the acceptance criteria when, at each enabled Licensed Property:

(a) Authorized Users can send and receive Guest Messages through each configured channel from the staff inbox;

(b) automated Guest Messages are triggered correctly by each mapped reservation status event in the Licensed Software;

(c) Guest Message history is visible from the guest profile in the Licensed Software;

(d) opt-out requests received through each configured channel are processed and further marketing Guest Messages are suppressed;

(e) quiet hours are enforced as configured; and

(f) strings matching the format of primary account numbers are masked in Guest Messages displayed in the staff inbox.

### A.4 Licensee Responsibilities

Licensee shall: (a) designate a project manager and property trainers; (b) provide brand guidelines, approved message content and translation review within five (5) Business Days after each request; (c) provide business information required for sender registration; (d) make Authorized Users available for training; and (e) perform acceptance testing within the Acceptance Period.

### A.5 Project Managers

Licensor: Ines Halvorsen, Senior Implementation Manager, ihalvorsen@kaidurt.com

Licensee: Priya Lindqvist, Director of Guest Experience Systems, plindqvist@steitonhospitality.com

IN WITNESS WHEREOF, the Parties have caused this Amendment to be executed by their duly authorized representatives as of the Amendment Effective Date.

**KAIDURT SYSTEMS, INC.**

By: ______________________________
Name: Marisol Vantreese
Title: Chief Executive Officer
Date: September 8, 2025

**STEITON HOSPITALITY GROUP, LLC**

By: ______________________________
Name: Desmond Arkwright
Title: President and Chief Operating Officer
Date: September 8, 2025