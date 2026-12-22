# AMENDMENT NO. 1 TO SOFTWARE LICENSE AGREEMENT

**DoseIQ Dosing-Control and Residual-Monitoring Software**

This Amendment No. 1 (this "**Amendment**") is entered into as of June 15, 2026 (the "**Amendment Effective Date**") by and between:

**Nalous Process Systems, LLC**, a Delaware limited liability company with its principal place of business at 4100 Brandywine Commerce Drive, Suite 300, Wilmington, Delaware 19803 ("**Licensor**"); and

**Bratoul Aquachem, Inc.**, a Delaware corporation with its principal place of business at 2250 Riverside Industrial Parkway, Pittsburgh, Pennsylvania 15222 ("**Licensee**").

Licensor and Licensee are each referred to as a "**Party**" and together as the "**Parties**".

## RECITALS

A. Licensor and Licensee are parties to a Software License Agreement dated as of March 2, 2026 (the "**Agreement**"), under which Licensor licenses the DoseIQ dosing-control and residual-monitoring software to Licensee and provides related deployment, support and maintenance services.

B. During the initial deployment phase under the Statement of Work, Licensee's operational technology security team and Licensor's product security team reviewed the security, vulnerability management and regulatory reporting arrangements for the Licensed Software as deployed at the Licensed Sites.

C. Following that review, the Parties wish to supplement the Agreement's provisions on security, vulnerability management, security assessments, regulatory reporting support, invoicing and business continuity testing, on the terms set out in this Amendment.

D. Section 19.8 of the Agreement provides that the Agreement may be amended only by a written instrument expressly referring to the Agreement and signed by authorized representatives of both Parties.

NOW, THEREFORE, in consideration of the mutual covenants set out below and other good and valuable consideration, the receipt and sufficiency of which are acknowledged, the Parties agree as follows.

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Defined Terms.** Capitalized terms used but not defined in this Amendment have the meanings given to them in the Agreement.

**1.2 Interpretation.** Section 1.2 of the Agreement applies to this Amendment as if set out in full, with references to "this Agreement" read as references to this Amendment.

**1.3 References.** From the Amendment Effective Date, each reference in the Agreement to "this Agreement", "hereunder", "hereof" or words of similar import, and each reference to the Agreement in any Order Document, shall mean and be a reference to the Agreement as amended by this Amendment.

## 2. AMENDMENTS TO SECTION 1 (DEFINITIONS AND INTERPRETATION)

**2.1 New Definitions.** Section 1.1 of the Agreement is amended by inserting the following definitions in the appropriate alphabetical order:

"**Critical Vulnerability**" means a Vulnerability with a base score of 9.0 or higher under the Common Vulnerability Scoring System (CVSS) version in general use at the time of assessment, or any Vulnerability that is being actively exploited and that may affect dosing control at a Licensed Site.

"**High Vulnerability**" means a Vulnerability with a base score of at least 7.0 and less than 9.0 under the Common Vulnerability Scoring System (CVSS) version in general use at the time of assessment.

"**OT Security Standard**" means the ISA/IEC 62443 series of standards for the security of industrial automation and control systems, as amended or replaced from time to time, together with any guidance on the security of water and wastewater system control software issued by the U.S. Environmental Protection Agency or the Cybersecurity and Infrastructure Security Agency that is generally applied by suppliers of such software.

"**Regulatory Authority**" means any federal, state or local governmental agency or body with jurisdiction over the operation of a Licensed Site or over drinking water, wastewater or chemical manufacturing activities conducted at a Licensed Site, including the U.S. Environmental Protection Agency and any state primacy agency.

"**Software Bill of Materials**" or "**SBOM**" means a formal, machine-readable inventory of the software components, libraries and modules contained in a release of the Licensed Software, including open source and third-party components identified under Section 2.5, prepared in SPDX or CycloneDX format or another format reasonably acceptable to Licensee.

"**Vulnerability**" means any weakness, flaw or defect in the Licensed Software, or in any component of it, that could be exploited to compromise the confidentiality, integrity or availability of the Licensed Software, Licensee Data or any chemical feed system controlled by the Licensed Software.

## 3. AMENDMENTS TO SECTION 5 (SUPPORT, MAINTENANCE AND SERVICE LEVELS)

**3.1 New Section 5.7.** Section 5 of the Agreement is amended by inserting the following new Section 5.7 immediately after Section 5.6:

> **5.7 Regulatory Reporting Support.** Licensor shall provide reasonable assistance to Licensee, as part of the Support Services and without additional charge, in connection with any inspection, sanitary survey, audit, information request or enforcement inquiry by a Regulatory Authority that relates to the operation of the Licensed Software at a Licensed Site, including by: (a) generating from the Licensed Software, within five (5) Business Days after Licensee's request (or such shorter period as a Regulatory Authority may require, where reasonably practicable), the dosing records, residual readings, alarm histories, operator action logs and audit trails held in the Licensed Software for the period specified by Licensee; (b) providing written descriptions of the data integrity, time-stamping and audit-trail functions of the Licensed Software in a form suitable for submission to a Regulatory Authority; and (c) making a technically qualified representative available, by telephone or video conference, to answer questions from Licensee or the Regulatory Authority concerning those functions. Licensor shall not communicate directly with any Regulatory Authority about Licensee, any Licensed Site or any Licensee Data except at Licensee's written request or as required by law, and in the latter case subject to Section 9.4.

## 4. AMENDMENTS TO SECTION 6 (FEES AND PAYMENT)

**4.1 Section 6.2.** Section 6.2 of the Agreement is amended by adding the following sentences at the end of that Section:

> Licensor shall submit each invoice electronically through Licensee's supplier invoicing portal, or by such other electronic means as Licensee may reasonably designate on not less than thirty (30) days' notice, and each invoice shall state the purchase order number issued by Licensee for the applicable Order Document. An invoice that does not state the applicable purchase order number, or that is not submitted in accordance with this Section 6.2, shall be deemed received on the date on which a conforming invoice is submitted. Licensee shall issue purchase order numbers promptly after execution of each Order Document and of each change order under Section 4.6, and shall not delay payment of any conforming invoice by reason of any internal purchase order process.

**4.2 No Change to Fees.** Nothing in this Amendment changes the amount of any Fees stated in the Order Form or the Statement of Work, and the services and obligations added by this Amendment are included within the existing Fees.

## 5. AMENDMENTS TO SECTION 7 (LICENSEE DATA AND SECURITY)

**5.1 Section 7.4.** Section 7.4 of the Agreement is amended by deleting the word "and" at the end of clause (d), replacing the full stop at the end of clause (e) with a semicolon, and inserting the following new clauses (f) and (g) after clause (e), so that the list of safeguards in Section 7.4 continues as follows:

> (f) design, development and maintenance of the Licensed Software, including its edge controller firmware and operator interface modules, in a manner consistent with the OT Security Standard, including the component requirements applicable to embedded devices and host applications, and the secure product development lifecycle requirements applicable to product suppliers; and
>
> (g) delivery to Licensee of a current Software Bill of Materials for the version of the Licensed Software deployed at the Licensed Sites (i) within thirty (30) days after the Amendment Effective Date, (ii) with each major version release and each Update that adds, removes or changes the version of any third-party or open source component, and (iii) at any other time within ten (10) Business Days after Licensee's reasonable request.

The final two sentences of Section 7.4 of the Agreement, beginning "Licensor shall maintain a SOC 2 Type II report", shall continue to apply following clause (g).

**5.2 New Section 7.8.** Section 7 of the Agreement is amended by inserting the following new Section 7.8 immediately after Section 7.7:

> **7.8 Vulnerability Management.**
>
> (a) *Monitoring.* Licensor shall maintain a documented vulnerability management program for the Licensed Software, including continuous monitoring of public vulnerability databases and vendor advisories for the components identified in the current Software Bill of Materials, and a publicly available process through which security researchers and customers can report suspected Vulnerabilities.
>
> (b) *Notification.* Licensor shall notify Licensee in writing, through the security contacts designated in the Statement of Work, within forty-eight (48) hours after Licensor confirms the existence of a Critical Vulnerability, and within five (5) Business Days after Licensor confirms the existence of a High Vulnerability, in each case affecting the version of the Licensed Software deployed at any Licensed Site. Each notice shall describe the Vulnerability, the affected components and versions, any known exploitation, and any interim mitigation measures recommended by Licensor.
>
> (c) *Remediation.* Licensor shall make available a patch, Update or other remediation that eliminates or effectively mitigates (i) each Critical Vulnerability within fifteen (15) days, and (ii) each High Vulnerability within forty-five (45) days, in each case after Licensor confirms its existence. Where a full remediation cannot reasonably be made available within the applicable period, Licensor shall, within that period, provide a documented compensating control or workaround that reduces the risk to a level reasonably acceptable to Licensee, together with a written plan and committed date for full remediation.
>
> (d) *Deployment at Licensed Sites.* Any remediation for edge controllers at a Licensed Site remains subject to Licensee's prior approval under Section 5.4. Licensor shall provide the testing information and rollback instructions reasonably required for Licensee to approve and schedule deployment, and, at Licensee's request, shall deploy the remediation remotely or on site in coordination with Licensee's operations personnel without additional charge.
>
> (e) *Relationship to Security Incidents.* The exploitation of a Vulnerability that results in a Security Incident shall be subject to Section 7.5 in addition to this Section 7.8.

**5.3 New Section 7.9.** Section 7 of the Agreement is further amended by inserting the following new Section 7.9 immediately after the new Section 7.8:

> **7.9 Security Assessments.**
>
> (a) *Questionnaires.* Licensor shall, no more than once in any twelve (12) month period, complete within thirty (30) days a written security questionnaire reasonably prepared by Licensee or based on a recognized industry questionnaire, and shall provide reasonable supporting documentation for its responses.
>
> (b) *Assessments.* In addition to the reports provided under Section 7.4, Licensee or an independent assessor appointed by Licensee and bound by confidentiality obligations no less protective than Section 9 may, no more than once in any twelve (12) month period and on at least thirty (30) days' prior written notice, conduct an assessment of Licensor's compliance with Sections 7.4, 7.5 and 7.8. Each assessment shall be conducted during Licensor's normal business hours, shall be limited to the systems, facilities, policies and personnel used to provide the Licensed Software and the Support Services to Licensee, and shall be conducted in a manner that does not unreasonably interfere with Licensor's operations or compromise the security of Licensor's other customers. Licensee shall bear its own costs of each assessment.
>
> (c) *Additional Assessments.* Notwithstanding the frequency limit in Section 7.9(b), Licensee may conduct an additional assessment within ninety (90) days after any Security Incident, or where required by a Regulatory Authority.
>
> (d) *Findings.* Licensor shall, within thirty (30) days after receiving a written report of any material deficiency identified in a questionnaire response or assessment, provide Licensee with a remediation plan reasonably acceptable to Licensee, and shall implement that plan in accordance with its timetable. Licensor shall report on its progress in implementing the plan at the governance meetings described in the Statement of Work or, if none are scheduled, monthly by email to the security contacts designated in the Statement of Work.
>
> (e) *Confidentiality.* All information disclosed by Licensor under this Section 7.9 is Confidential Information of Licensor, and Licensee's assessment reports are Confidential Information of each Party.

## 6. AMENDMENTS TO SECTION 15 (EFFECTS OF TERMINATION; TRANSITION)

**6.1 Section 15.4.** Section 15.4 of the Agreement is amended by inserting "5.7 (in respect of inspections, audits, requests and inquiries relating to periods during the Term or any transition period)," immediately after "1," so that Section 5.7 is included among the provisions that survive expiry or termination of the Agreement to the extent stated.

## 7. AMENDMENTS TO SECTION 19 (GENERAL)

**7.1 Section 19.3.** Section 19.3 of the Agreement is amended by adding the following sentences at the end of that Section:

> Licensor's annual test of its business continuity and disaster recovery plan shall include at least one scenario involving the loss of hosted components of the Licensed Software and the resulting reversion of chemical feed systems to the local fail-safe dosing settings described in Section 5.5. At Licensee's request, Licensor shall permit Licensee's operations and security personnel to observe or participate in that scenario, and shall coordinate with Licensee a joint tabletop exercise, not more than once in any twelve (12) month period, covering the Parties' respective responses to a Security Incident affecting dosing control at a Licensed Site. Licensor shall provide Licensee with a written summary of the results of each such test and exercise, including any corrective actions identified and the timetable for their completion, within thirty (30) days after its completion.

## 8. IMPLEMENTATION

**8.1 Initial Deliverables.** Within thirty (30) days after the Amendment Effective Date, Licensor shall deliver to Licensee: (a) the first Software Bill of Materials under Section 7.4(g) of the Agreement, as amended; (b) a written summary of Licensor's vulnerability management program described in Section 7.8(a) of the Agreement, as amended, including the reporting process available to security researchers and customers; and (c) a written description of the extent to which the current version of the Licensed Software conforms to the OT Security Standard, identifying any requirement with which it does not yet conform and Licensor's plan and timetable for achieving conformity.

**8.2 Security Contacts.** Each Party shall, within ten (10) Business Days after the Amendment Effective Date, designate in writing to the other Party at least two individuals who shall act as its security contacts for purposes of Sections 7.5, 7.8 and 7.9 of the Agreement, as amended, and shall keep that designation current. Until the Statement of Work is updated to reflect those designations, the designations made under this Section 8.2 shall be treated as designations in the Statement of Work for the purposes of those Sections.

**8.3 Prior Notices.** Nothing in this Amendment affects the validity of any notice, approval, change order or acceptance given or made under the Agreement before the Amendment Effective Date.

## 9. REPRESENTATIONS AND WARRANTIES

**9.1 Mutual.** Each Party represents and warrants to the other Party that: (a) it has full power and authority to enter into and perform this Amendment; (b) the execution and performance of this Amendment have been duly authorized by all necessary corporate or limited liability company action; and (c) this Amendment constitutes its legal, valid and binding obligation, enforceable against it in accordance with its terms, subject to applicable bankruptcy, insolvency and similar laws affecting creditors' rights generally and to general principles of equity.

**9.2 Licensor.** Licensor represents and warrants to Licensee that, as of the Amendment Effective Date: (a) it has no knowledge of any Critical Vulnerability affecting the version of the Licensed Software deployed at any Licensed Site that has not been disclosed to Licensee in writing; and (b) no Security Incident has occurred since the Effective Date that has not been notified to Licensee under Section 7.5 of the Agreement.

## 10. GUARANTOR ACKNOWLEDGMENT

**10.1 Acknowledgment.** Licensor shall procure that Nalous Holdings Ltd, as guarantor of Licensor's obligations under the Agreement pursuant to Section 19.1 of the Agreement, executes the acknowledgment set out at the end of this Amendment, confirming that its guaranty extends to Licensor's obligations under the Agreement as amended by this Amendment.

**10.2 Delivery.** Licensor shall deliver the executed acknowledgment to Licensee concurrently with Licensor's execution of this Amendment.

## 11. GENERAL

**11.1 Ratification.** Except as expressly amended by this Amendment, the Agreement and each Order Document remain unchanged and in full force and effect, and are ratified and confirmed by the Parties.

**11.2 No Waiver.** The execution of this Amendment shall not operate as a waiver of any right, power or remedy of either Party under the Agreement, or constitute a waiver of any provision of the Agreement, except as expressly stated in this Amendment.

**11.3 Governing Law and Forum.** Section 18 of the Agreement applies to this Amendment as if set out in full, with references to "this Agreement" read as references to this Amendment.

**11.4 Notices.** Notices relating to this Amendment shall be given in accordance with Section 17 of the Agreement.

**11.5 Severability.** If any provision of this Amendment is held invalid, illegal or unenforceable in any respect, that provision shall be enforced to the maximum extent permissible, and the remaining provisions of this Amendment and of the Agreement shall continue in full force and effect.

**11.6 Costs.** Each Party shall bear its own costs and expenses incurred in connection with the negotiation, preparation and execution of this Amendment.

**11.7 Headings.** Headings in this Amendment are for convenience only and do not affect its interpretation.

**11.8 Counterparts and Electronic Signatures.** This Amendment may be executed in counterparts, each of which shall be deemed an original and all of which together shall constitute one instrument. Signatures delivered by PDF or by a recognized electronic signature service shall be deemed original signatures for all purposes.

*[Signature page follows]*

---

## SIGNATURE PAGE

IN WITNESS WHEREOF, the Parties have caused this Amendment No. 1 to Software License Agreement to be executed by their duly authorized representatives as of the Amendment Effective Date.

**NALOUS PROCESS SYSTEMS, LLC**

By: ______________________________
Name: Daniel R. Whitcombe
Title: Chief Executive Officer
Date: June 15, 2026

**BRATOUL AQUACHEM, INC.**

By: ______________________________
Name: Elena M. Castellano
Title: Executive Vice President and Chief Operating Officer
Date: June 15, 2026

---

## GUARANTOR ACKNOWLEDGMENT

Nalous Holdings Ltd, as guarantor of the obligations of Nalous Process Systems, LLC under the Software License Agreement dated as of March 2, 2026 between Nalous Process Systems, LLC and Bratoul Aquachem, Inc., acknowledges that it has read Amendment No. 1 set out above and consents to its terms, and confirms that its guaranty remains in full force and effect and extends to the obligations of Nalous Process Systems, LLC under that Software License Agreement as amended by Amendment No. 1.

**NALOUS HOLDINGS LTD**

By: ______________________________
Name: Margaret A. Thorne
Title: Director
Date: June 15, 2026