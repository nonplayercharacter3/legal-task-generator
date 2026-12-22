# AMENDMENT NO. 1 TO SOFTWARE LICENSE AGREEMENT

**Amendment No.:** 1

**Reference Agreement:** Software License Agreement dated February 2, 2026, between Vapous Systems, LLC and Seibourt Battery Recovery, Inc. (the "**License Agreement**"), and Order Form No. VS-SBR-2026-001 issued under the License Agreement (the "**Order Form**")

This Amendment No. 1 (this "**Amendment**") is entered into as of the Amendment Effective Date (defined below) by and between:

**Vapous Systems, LLC**, a Delaware limited liability company with its principal office at 88 Harborview Drive, Suite 600, Boston, Massachusetts 02210 ("**Licensor**"); and

**Seibourt Battery Recovery, Inc.**, a Delaware corporation with its principal office at 2150 Lithium Way, Sparks, Nevada 89437 ("**Licensee**").

Licensor and Licensee are each a "**Party**" and together the "**Parties**."

## Recitals

A. Licensor and Licensee are parties to the License Agreement, under which Licensor licenses its FluxTrace chain-of-custody and process-control software to Licensee, and to the Order Form, which sets out the Deployment Site, the Licensed Lines, the Fees and other commercial terms.

B. The Parties wish to expand the exclusions from the limitations of liability in Section 11.3 of the License Agreement so that they also extend to claims of infringement of third-party intellectual property.

C. Since the Software has entered production use at the Deployment Site, Licensee has identified additional regulatory reporting and systems integration requirements, and the Parties wish to add those requirements to the Order Form, together with certain related changes to the support terms in Exhibit A to the License Agreement.

D. Section 15.9 of the License Agreement provides that no amendment of the License Agreement or the Order Form is effective unless it is in writing and signed by authorized representatives of both Parties. This Amendment is an Amendment within the meaning of Section 1.1 of the License Agreement.

In consideration of the mutual promises in this Amendment, the Parties agree as follows.

## 1. Definitions and Interpretation

**1.1 Defined Terms.** Capitalized terms used but not defined in this Amendment have the meanings given to them in the License Agreement or, where not defined in the License Agreement, in the Order Form.

**1.2 Additional Definitions.** In this Amendment:

"**Amendment Effective Date**" means the date on which this Amendment has been signed by authorized representatives of both Parties, being the later of the dates set out beneath the Parties' signatures below.

"**Battery Traceability Data Set**" means the structured data set described in Section 3.2 of this Amendment.

"**WMS**" means Licensee's warehouse management system used at the Deployment Site for the receipt, storage, put-away and dispatch of feedstock, intermediate products and finished goods.

"**WMS Integration Services**" means the services described in Section 4.2 of this Amendment.

**1.3 Interpretation.** Section 1.4 of the License Agreement applies to this Amendment as if set out in full in it, with references to "this License Agreement" read as references to this Amendment.

**1.4 Section References.** References in this Amendment to Sections are to sections of this Amendment unless stated to be references to the License Agreement, the Order Form or Exhibit A to the License Agreement.

## 2. Amendment to Section 11.3 of the License Agreement

**2.1 Replacement of Section 11.3.** With effect from the Amendment Effective Date, Section 11.3 of the License Agreement is deleted and replaced in its entirety with the following:

> **11.3 Exclusions.** The limitations and exclusions in Sections 11.1 and 11.2 shall not apply to:
>
> (a) a Party's indemnification obligations under Section 10;
>
> (b) a Party's gross negligence, fraud or wilful misconduct; or
>
> (c) Licensor's liability for any infringement, misappropriation or other violation of the Intellectual Property Rights of a third party by the Software or the Documentation, or by Licensee's use of either in accordance with the Agreement.

**2.2 Cross-References.** References in Sections 11.1 and 11.2 of the License Agreement to "Section 11.3" are references to Section 11.3 as replaced by Section 2.1 of this Amendment.

**2.3 Application.** Section 11.3 of the License Agreement, as replaced by Section 2.1 of this Amendment, applies to claims first made after the Amendment Effective Date.

## 3. Additional Regulatory Reports

**3.1 Amendment to Order Form Section 10.1.** With effect from the Amendment Effective Date, Section 10.1 of the Order Form is amended by deleting the word "and" at the end of paragraph (d), replacing the full stop at the end of paragraph (e) with "; and", and inserting the following new paragraph (f) after paragraph (e):

> (f) the Battery Traceability Data Set described in Section 3.2 of Amendment No. 1, for each lot of refined material and intermediate product dispatched from the Deployment Site, in a structured, machine-readable format suitable for submission to Licensee's customers and their battery traceability and digital product passport platforms.

**3.2 Battery Traceability Data Set.** The Battery Traceability Data Set shall contain, for each lot of refined material or intermediate product dispatched from the Deployment Site, the following data elements, to the extent the underlying data is captured in Licensee Data:

(a) the unique lot identifier assigned under Section 9.1(a) of the Order Form and the lot identifiers of each inbound lot of batteries, battery components or black mass from which the dispatched lot was derived;

(b) for each inbound lot, the supplier, the country of origin declared by the supplier, the category of feedstock (including manufacturing scrap, end-of-life batteries and black mass) and the date of receipt;

(c) the mass of the dispatched lot and the assay values for lithium, nickel, cobalt, manganese and copper associated with it under Section 9.1(d) of the Order Form;

(d) the recycled-content share of the dispatched lot by element, calculated using the mass balance method configured in the Software under Section 9.1(c) of the Order Form;

(e) the processing stages and Licensed Lines through which the dispatched lot passed, with dates of entry and exit at each stage;

(f) the certificates of recycling and certificates of destruction associated with the inbound lots, by reference number; and

(g) the date of dispatch, the consignee and the shipment reference.

**3.3 Format and Delivery.** Licensor shall make the Battery Traceability Data Set available for generation from the Software in JSON and CSV formats, with a published data dictionary, and through an outbound application programming interface that Licensee may enable for each customer at Licensee's discretion. Licensee shall control which customers receive the Battery Traceability Data Set and which data elements are included for each customer. The Software shall not transmit any Battery Traceability Data Set to any person other than as configured by Licensee.

**3.4 Release Timing.** Licensor shall make the functionality described in Sections 3.1 to 3.3 available to Licensee as an Update within one hundred twenty (120) days after the Amendment Effective Date. Licensor shall deliver a test version in Licensee's non-production environment provided under Section 11.2 of the Order Form not less than thirty (30) days before the Update is released for production use, and Licensee may conduct acceptance testing of that functionality on the basis described in Section 4.3 of the License Agreement.

**3.5 Format Changes.** Section 10.2 of the Order Form applies to the Battery Traceability Data Set. Where a recognized industry or regulatory standard for battery traceability or digital product passports is published or revised after the Amendment Effective Date, Licensor shall, on Licensee's written request, meet with Licensee within thirty (30) days to agree in good faith on the changes required to align the Battery Traceability Data Set with that standard and the timetable for their release.

**3.6 Fees.** The functionality described in this Section 3 is provided as part of the Software and the Support Services and is included in the Line Subscription Fees. No additional Fees are payable for it.

## 4. Warehouse Management System Integration

**4.1 Amendment to Order Form Section 8.2.** With effect from the Amendment Effective Date, the table in Section 8.2 of the Order Form is amended by adding the following row at the end:

> | Warehouse management system (WMS) | Licensee's WMS for feedstock, intermediate and finished-goods storage at the Deployment Site | Bidirectional exchange of lot, location, put-away and dispatch data through REST API |

**4.2 WMS Integration Services.** Licensor shall perform the following WMS Integration Services:

(a) a requirements workshop at the Deployment Site with Licensee's warehouse, operations and information technology personnel, and preparation of an interface specification for Licensee's approval;

(b) design and build of the WMS interface in accordance with the approved interface specification, including mapping of lot identifiers, storage locations and custody transfer points between the Software and the WMS;

(c) configuration of exception handling so that discrepancies between WMS location data and Chain-of-Custody Records are flagged in the Software for review by Licensee's supervisors;

(d) testing of the interface in Licensee's non-production environment, followed by support of Licensee's acceptance testing of the interface on the basis described in Section 4.3 of the License Agreement;

(e) deployment of the interface to production on a date agreed with Licensee that does not fall within a scheduled production campaign notified to Licensor in advance; and

(f) remote hypercare support for ten (10) business days after deployment of the interface to production.

**4.3 Project Plan.** Within fifteen (15) business days after the Amendment Effective Date, Licensor shall deliver to Licensee for approval a written project plan for the WMS Integration Services setting out the tasks, milestones, responsibilities and target dates. Licensee shall not unreasonably withhold or delay its approval. Section 4.2 of the License Agreement applies to that project plan as if it were an implementation plan.

**4.4 Licensee Responsibilities.** Licensee shall make available the WMS vendor's interface documentation, a WMS test instance and reasonable access to Licensee's WMS administrator. Licensee shall be responsible for any configuration of, or fees payable to the vendor of, the WMS. Section 4.6 of the License Agreement applies to the WMS Integration Services.

**4.5 Fees for WMS Integration Services.** The WMS Integration Services shall be charged at the rate for professional services outside the scope of the Order Form set out in Section 6.2 of the Order Form, being $245 per hour. Licensor estimates that the WMS Integration Services will require two hundred forty (240) hours. Licensor shall not exceed two hundred eighty (280) hours without Licensee's prior written approval, and Licensee shall not be liable to pay for any hours in excess of that number that have not been so approved. Licensor shall invoice the WMS Integration Services monthly in arrears, with each invoice accompanied by a time report identifying the personnel, hours and tasks performed.

**4.6 Expenses.** Travel and out-of-pocket expenses incurred in performing the WMS Integration Services on site shall be reimbursable only in accordance with Section 5.7 of the License Agreement.

**4.7 Warranty and Support.** Upon deployment to production, the WMS interface shall form part of the Software for all purposes of the Agreement, including Sections 9.2, 9.3 and 9.4 of the License Agreement and the Support Services, and the functional requirement in Section 9.1(b) of the Order Form shall include the exchange of lot location data with the WMS.

## 5. Amendments to Exhibit A to the License Agreement

**5.1 Root Cause Analysis.** With effect from the Amendment Effective Date, Exhibit A to the License Agreement is amended by inserting the following new Section A.9 after Section A.8:

> **A.9 Root Cause Analysis.** Within ten (10) business days after resolution of any Severity 1 issue, and within fifteen (15) business days after resolution of any Severity 2 issue that has recurred more than once in any rolling period of ninety (90) days, Licensor shall deliver to Licensee a written root cause analysis report describing: (a) the timeline of the issue, from first occurrence to resolution; (b) the root cause of the issue, to the extent determined; (c) the impact of the issue on the hosted components, the on-premises components and the Licensed Lines, including any period during which Chain-of-Custody Records were captured locally under Section A.5; (d) the corrective actions taken; and (e) the preventive measures Licensor will implement, with target dates. Licensor's project manager shall, on Licensee's request, review each root cause analysis report with Licensee's project manager by video conference within five (5) business days after its delivery.

**5.2 Quarterly Service Review.** With effect from the Amendment Effective Date, Exhibit A to the License Agreement is amended by inserting the following new Section A.10 after Section A.9:

> **A.10 Quarterly Service Review.** Within twenty (20) business days after the end of each calendar quarter, the Parties' project managers shall meet, in person at the Deployment Site or by video conference, to review the monthly reports delivered under Section A.7 for that quarter, the root cause analysis reports delivered under Section A.9, the status of open support tickets, planned Updates and major releases, and any planned changes to Licensee's operations at the Deployment Site that may affect the Software. Licensor shall circulate a written agenda at least five (5) business days before each review and written minutes within five (5) business days after it.

**5.3 Support Contacts.** With effect from the Amendment Effective Date, Section 11.5 of the Order Form is amended by deleting "up to eight (8) authorized support contacts" and replacing it with "up to twelve (12) authorized support contacts".

## 6. Source Code Escrow

**6.1 Request.** Licensee confirms that it requests, under Section 15.8 of the License Agreement, that Licensor enter into the source code escrow agreement described in that Section.

**6.2 Timing and Scope.** Licensor shall enter into the escrow agreement with Licensee and a recognized escrow agent selected by Licensor and reasonably acceptable to Licensee within forty-five (45) days after the Amendment Effective Date, and shall make the initial deposit within thirty (30) days after the escrow agreement is signed. The deposit shall include, in addition to the source code for the on-premises components of the Software, the build instructions, the list of third-party components and their versions, and such other materials as are reasonably necessary to enable a reasonably skilled programmer to compile, maintain and support the on-premises components.

**6.3 Verification.** Licensee may, no more than once in any twelve (12) month period and at Licensee's cost, request that the escrow agent perform a standard verification of the deposit. Licensor shall cooperate with the escrow agent in any such verification and shall correct any deficiency identified in the deposit within thirty (30) days after notice from the escrow agent.

**6.4 Fees.** The escrow agent's fees shall be borne in accordance with Section 15.8 of the License Agreement.

## 7. Representations

**7.1 Mutual Representations.** Each Party represents and warrants to the other Party that: (a) it has full power and authority to enter into and perform this Amendment; (b) the execution and performance of this Amendment have been duly authorized by all necessary corporate or limited liability company action; and (c) this Amendment constitutes its legal, valid and binding obligation, enforceable in accordance with its terms.

**7.2 Software Warranty.** Licensor's warranties in Sections 9.2, 9.3, 9.4 and 9.5 of the License Agreement apply to the functionality and services provided under Sections 3 and 4 of this Amendment.

## 8. Effect of Amendment

**8.1 Continuing Effect.** Except as expressly amended by this Amendment, the License Agreement, the Order Form and Exhibit A to the License Agreement remain unchanged and in full force and effect. From the Amendment Effective Date, each reference in the License Agreement or the Order Form to "this License Agreement", "this Order Form", "the Agreement" or words of similar import shall be read as a reference to that document as amended by this Amendment.

**8.2 Part of the Agreement.** This Amendment forms part of the Agreement as defined in Section 1.1 of the License Agreement.

**8.3 No Waiver.** Nothing in this Amendment operates as a waiver of any right or remedy of either Party under the License Agreement or the Order Form arising before the Amendment Effective Date, except as expressly set out in this Amendment.

## 9. General

**9.1 Governing Law and Disputes.** This Amendment and any dispute or claim arising out of or relating to it shall be governed by and construed in accordance with the laws of the State of New York, and Sections 14.2 to 14.5 of the License Agreement apply to any dispute arising out of or relating to this Amendment.

**9.2 Notices.** Notices relating to this Amendment shall be given in accordance with Section 15.1 of the License Agreement.

**9.3 Confidentiality.** The terms of this Amendment are Confidential Information of both Parties under Section 8.1 of the License Agreement.

**9.4 Severability.** Section 15.10 of the License Agreement applies to this Amendment.

**9.5 Further Assurances.** Each Party shall, at the request of the other Party, execute such further documents and take such further actions as are reasonably necessary to give full effect to this Amendment.

**9.6 Counterparts and Electronic Signatures.** This Amendment may be executed in counterparts, each of which is an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and electronic signature platforms, are effective as original signatures.

**9.7 Headings.** Headings in this Amendment are for convenience only and do not affect its interpretation.

---

**IN WITNESS WHEREOF**, the Parties have caused this Amendment No. 1 to be executed by their duly authorized representatives as of the Amendment Effective Date.

**VAPOUS SYSTEMS, LLC**

By: ______________________________
Name:
Title:
Date:

**SEIBOURT BATTERY RECOVERY, INC.**

By: ______________________________
Name:
Title:
Date: