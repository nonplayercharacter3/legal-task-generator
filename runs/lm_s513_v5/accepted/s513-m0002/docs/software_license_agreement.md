# SOFTWARE LICENSE AGREEMENT

This Software License Agreement (this "**Agreement**") is entered into and made effective as of March 1, 2024 (the "**Effective Date**") by and between **Glorond Controls, Inc.**, a Delaware corporation with its principal place of business at 4100 Meridian Park Drive, Suite 300, Wilmington, Delaware 19803 ("**Licensor**" or "**Glorond**"), and **Draigair Thermal Services, LLC**, a Delaware limited liability company with its principal place of business at 1850 Cascade Commerce Way, Reston, Virginia 20190 ("**Licensee**" or "**Draigair**"). Licensor and Licensee are each referred to in this Agreement as a "**Party**" and together as the "**Parties**."

## RECITALS

A. Licensor develops, licenses and supports the cooling-control software platform known as "ThermaGrid Orchestrator," which monitors thermal conditions and directs the operation of liquid-cooling and air-cooling infrastructure in data center environments.

B. Licensee designs, installs, commissions and services liquid-cooling and air-cooling systems in data centers. Licensee also provides cooling installation and maintenance services to third-party data center operators, including colocation providers, hyperscale operators and enterprise owners of data center facilities.

C. Licensee wishes to obtain, and Licensor is willing to grant, a license to install and use ThermaGrid Orchestrator at the Licensed Sites, on the terms and subject to the conditions of this Agreement.

NOW, THEREFORE, in consideration of the mutual covenants set out in this Agreement and for other good and valuable consideration, the receipt and sufficiency of which are acknowledged, the Parties agree as follows:

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Definitions.** In this Agreement, the following capitalized terms have the meanings set out below:

"**Affiliate**" means, with respect to a Party, any entity that directly or indirectly controls, is controlled by, or is under common control with that Party, where "control" means ownership of more than fifty percent (50%) of the voting interests of the entity or the power to direct its management and policies, by contract or otherwise, for so long as that control exists.

"**Authorized Users**" means the employees, individual contractors and agents of Licensee and its Affiliates who are authorized by Licensee to access and use the Licensed Software on Licensee's behalf and who are bound by obligations of confidentiality and use restrictions at least as protective of Licensor as those set out in this Agreement.

"**Business Day**" means any day other than a Saturday, Sunday or a day on which commercial banks in Wilmington, Delaware are authorized or required by law to close.

"**Confidential Information**" has the meaning given in Section 9.1.

"**Control Outputs**" means the setpoints, commands, sequences, alarms and other instructions that the Licensed Software generates and transmits to cooling equipment, building management systems or other connected devices.

"**Data Processing Addendum**" or "**DPA**" means the Data Processing Addendum entered into between the Parties in connection with this Agreement, as amended from time to time.

"**Defect**" means any failure of the Licensed Software to operate in material conformity with the Documentation, including any error, malfunction, bug or interruption that prevents the Licensed Software from performing its functions.

"**Documentation**" means the user manuals, installation guides, technical specifications, release notes and other written or electronic materials describing the functionality, configuration and operation of the Licensed Software that Licensor makes available to Licensee, as updated by Licensor from time to time.

"**Fees**" means the Annual License Fee and any other fees, charges or amounts payable by Licensee under this Agreement or any Statement of Work.

"**Initial Term**" has the meaning given in Section 12.1.

"**Intellectual Property Rights**" means all patents, copyrights, trademarks, trade secrets, rights in software and databases, moral rights, rights in know-how and all other intellectual property and proprietary rights, whether registered or unregistered, anywhere in the world, together with all applications, renewals and extensions of any of them.

"**Licensed Sites**" means the data center sites identified as Licensed Sites in a Statement of Work, being, as of the Effective Date, Ashburn, VA; Hillsboro, OR; Phoenix, AZ; Columbus, OH, together with any additional site added by a Statement of Work or amendment executed by both Parties.

"**Licensed Software**" means ThermaGrid Orchestrator in object code form, including its server components, edge controller firmware, operator console, application programming interfaces and integration adapters, together with all Updates and Upgrades provided by Licensor under this Agreement, and the Documentation.

"**Licensee Data**" means all data, telemetry, sensor readings, configuration settings, facility information and other information that Licensee or its Authorized Users input into, or that are collected or generated by, the Licensed Software in the course of Licensee's use of it, including any Personal Data.

"**Licensee Facilities**" means any data center facility owned, operated, managed or serviced by Licensee or any Affiliate, anywhere in the world.

"**Personal Data**" has the meaning given in the Data Processing Addendum.

"**Quality Agreement**" means the Software Quality Agreement entered into between the Parties in connection with this Agreement, which sets out the Parties' respective responsibilities for software quality, validation testing, release management, change control and defect handling, as amended from time to time.

"**Renewal Term**" has the meaning given in Section 12.2.

"**Service Credit**" has the meaning given in Section 7.4.

"**Severity 1 Defect**" means a Defect resulting in loss of automated cooling control at any single Licensed Site, such that the Licensed Software is unable to monitor thermal conditions or to issue Control Outputs to the cooling infrastructure at that Licensed Site.

"**Severity 2 Defect**" means a Defect that materially degrades a material function of the Licensed Software at one or more Licensed Sites, including the loss of redundancy, the failure of alarm or reporting functions, or the failure of optimization routines, but that does not constitute a Severity 1 Defect.

"**Severity 3 Defect**" means any Defect that is not a Severity 1 Defect or a Severity 2 Defect, including cosmetic errors, documentation errors and minor functional issues for which a reasonable workaround exists.

"**Statement of Work**" or "**SOW**" means a statement of work executed by both Parties that references this Agreement and describes the Licensed Sites, Fees, implementation services, site responsibilities and other matters agreed by the Parties.

"**Support Services**" means the maintenance and support services described in Section 7.

"**Term**" means the Initial Term together with any Renewal Terms.

"**Third-Party Components**" means software, libraries or other materials owned by a third party and incorporated into or distributed with the Licensed Software.

"**Updates**" means bug fixes, patches, workarounds, maintenance releases and minor version releases of the Licensed Software that Licensor makes generally available to its licensees.

"**Upgrades**" means major version releases of the Licensed Software that Licensor makes generally available to its licensees who are current on support, excluding any product or module that Licensor markets and prices separately.

**1.2 Interpretation.** In this Agreement: (a) headings are for convenience only and do not affect interpretation; (b) the words "include," "includes" and "including" are deemed to be followed by "without limitation"; (c) references to Sections and Exhibits are to sections of and exhibits to this Agreement unless stated otherwise; (d) the singular includes the plural and vice versa; (e) references to any statute or regulation include that statute or regulation as amended or replaced from time to time; and (f) references to "days" mean calendar days unless Business Days are specified.

## 2. LICENSE GRANT

**2.1 License.** Subject to the terms and conditions of this Agreement and Licensee's payment of the Fees, Licensor grants to Licensee, during the Term, a non-transferable (except as permitted under Section 15.6), non-sublicensable (except as permitted under Section 2.3) license to install, execute and use the Licensed Software at the Licensed Sites solely for the purpose of monitoring and controlling the cooling infrastructure at those Licensed Sites.

**2.2 Copies.** Licensee may make a reasonable number of copies of the Licensed Software for backup, disaster recovery, testing and staging purposes, provided that each copy retains all proprietary notices of Licensor and that copies used for testing and staging are not used to control production cooling infrastructure. Licensee may reproduce the Documentation as reasonably necessary to support its use of the Licensed Software in accordance with this Agreement.

**2.3 Authorized Users and Contractors.** Licensee may permit its Authorized Users and its Affiliates to use the Licensed Software on Licensee's behalf in accordance with this Agreement. Licensee may permit third-party contractors engaged to perform installation, commissioning or maintenance work at a Licensed Site to access the Licensed Software solely to perform services for Licensee. Licensee is responsible for the acts and omissions of its Authorized Users, Affiliates and contractors as if they were Licensee's own.

**2.4 Site Owners and Operators.** Where a Licensed Site is owned or operated by a customer of Licensee, Licensee may permit personnel of that customer to view dashboards, reports and alarms generated by the Licensed Software through the operator console, provided that such personnel do not modify configurations or Control Outputs except under the supervision of Licensee.

**2.5 Additional Licensed Sites.** Licensee may request that additional data center sites be added as Licensed Sites. Any additional Licensed Site will be added by a Statement of Work or an amendment executed by both Parties that sets out the applicable Fees and implementation terms.

**2.6 Exclusive Use.** During the Term, Licensee shall exclusively use the Licensed Software for cooling control at all Licensee Facilities. Licensee shall not, and shall cause its Affiliates not to, license, install, deploy, configure, operate or support any cooling-control, thermal-orchestration or comparable software or platform supplied by any person other than Licensor at any Licensee Facility.

**2.7 Reservation of Rights.** Except for the rights expressly granted to Licensee in this Agreement, Licensor reserves all right, title and interest in and to the Licensed Software and all Intellectual Property Rights in it. No implied licenses are granted under this Agreement, whether by estoppel, implication or otherwise.

## 3. RESTRICTIONS AND LICENSEE OBLIGATIONS

**3.1 Restrictions.** Except as expressly permitted by this Agreement or as required by applicable law notwithstanding a contractual prohibition, Licensee shall not, and shall not permit any third party to:

(a) copy, modify, translate or create derivative works of the Licensed Software;

(b) reverse engineer, decompile, disassemble or otherwise attempt to derive the source code, algorithms or underlying structure of the Licensed Software;

(c) rent, lease, lend, sell, sublicense, distribute or otherwise transfer the Licensed Software, or use the Licensed Software to provide service bureau, time-sharing or hosted services to third parties;

(d) remove, alter or obscure any proprietary notice, label or mark on the Licensed Software or Documentation;

(e) circumvent, disable or interfere with any license key, security feature or usage-control mechanism of the Licensed Software;

(f) use the Licensed Software to develop a competing product or to benchmark the Licensed Software for publication without Licensor's prior written consent; or

(g) use the Licensed Software in violation of applicable law.

**3.2 Licensee Environment.** Licensee is responsible for procuring, installing and maintaining the servers, network infrastructure, operating systems, sensors, controllers and other hardware and software required to operate the Licensed Software in accordance with the minimum system requirements set out in the Documentation, except to the extent a Statement of Work allocates any such responsibility to Licensor.

**3.3 Site Access.** Where Licensor personnel are required to attend a Licensed Site to perform implementation services or Support Services, Licensee shall use commercially reasonable efforts to arrange access for those personnel, subject to the site owner's security, safety and access policies. Licensor personnel shall comply with all such policies notified to Licensor in advance.

**3.4 Usage Records.** Licensee shall maintain accurate records sufficient to demonstrate its compliance with the license scope set out in Section 2 and shall provide those records to Licensor upon Licensor's reasonable written request, not more than once in any twelve (12) month period. Licensor may, upon not less than thirty (30) days' prior written notice and during Licensee's normal business hours, audit Licensee's use of the Licensed Software to verify compliance with this Agreement. Any such audit shall be conducted in a manner that does not unreasonably interfere with Licensee's operations and shall be at Licensor's expense, unless the audit reveals an underpayment of Fees exceeding five percent (5%) for the audited period, in which case Licensee shall reimburse Licensor's reasonable audit costs in addition to paying the underpaid Fees.

## 4. DELIVERY, IMPLEMENTATION AND STATEMENTS OF WORK

**4.1 Delivery.** Licensor shall make the Licensed Software and the Documentation available to Licensee by secure electronic download within ten (10) Business Days after the Effective Date, together with license keys for each Licensed Site.

**4.2 Statements of Work.** Implementation, configuration, integration, commissioning and other professional services relating to the Licensed Software shall be performed under one or more Statements of Work. Each Statement of Work is governed by and incorporated into this Agreement. Each Statement of Work shall describe, as applicable, the Licensed Sites covered, the services to be performed, the deliverables, the Fees, the project schedule, and the respective site responsibilities of the Parties.

**4.3 Change Requests.** Either Party may request changes to the scope of services under a Statement of Work by submitting a written change request. No change shall be binding unless set out in a written change order or amendment executed by authorized representatives of both Parties.

**4.4 Acceptance.** Unless a Statement of Work provides otherwise, the Licensed Software shall be deemed accepted at each Licensed Site upon the earlier of (a) Licensee's written confirmation that the Licensed Software has successfully completed the site acceptance testing described in the applicable Statement of Work, or (b) Licensee's use of the Licensed Software to control production cooling infrastructure at that Licensed Site for a continuous period of thirty (30) days without written notice of a Severity 1 Defect or Severity 2 Defect.

**4.5 Licensor Personnel.** Licensor shall assign suitably qualified and experienced personnel to perform services under each Statement of Work and may replace personnel on reasonable prior notice to Licensee, provided that any replacement has comparable qualifications and experience. Licensor shall remain responsible for the performance of its personnel and subcontractors.

## 5. FEES AND PAYMENT

**5.1 Fees.** Licensee shall pay the Annual License Fee and other Fees set out in each Statement of Work. Except as otherwise set out in a Statement of Work, the Annual License Fee is payable annually in advance and includes the Support Services described in Section 7 for the Licensed Sites.

**5.2 Invoicing and Payment.** Licensor shall invoice the Annual License Fee on or after the first day of each contract year and shall invoice professional services fees monthly in arrears, unless a Statement of Work provides otherwise. Licensee shall pay each undisputed invoice within forty-five (45) days after receipt. Payments shall be made in United States dollars by electronic funds transfer to the account designated by Licensor in writing.

**5.3 Disputed Invoices.** If Licensee disputes any invoice in good faith, Licensee shall notify Licensor in writing before the payment due date, identifying the disputed amount and the basis for the dispute, and shall pay the undisputed portion when due. The Parties shall work together in good faith to resolve the dispute within thirty (30) days after Licensee's notice. Licensee's good-faith withholding of disputed amounts shall not constitute a breach of this Agreement.

**5.4 Late Payment.** Undisputed amounts not paid when due shall accrue interest at the lesser of one percent (1%) per month or the maximum rate permitted by applicable law, from the due date until paid.

**5.5 Taxes.** All Fees are exclusive of sales, use, value-added, goods and services, excise and similar taxes, duties and charges. Licensee shall pay all such taxes imposed in connection with this Agreement, other than taxes based on Licensor's net income, property or employees. If Licensee is required by law to withhold any tax from a payment, Licensee shall pay the withheld amount to the relevant taxing authority and provide Licensor with evidence of payment.

**5.6 Expenses.** Licensee shall reimburse Licensor for reasonable, documented travel and out-of-pocket expenses incurred in performing services at a Licensed Site, to the extent provided in the applicable Statement of Work and incurred in accordance with Licensee's travel policy as provided to Licensor in writing.

**5.7 Adjustment of Fees.** The Fees may be adjusted only as provided in a Statement of Work or in an amendment to this Agreement executed in accordance with Section 15.9.

## 6. LICENSEE DATA AND DATA PROTECTION

**6.1 Ownership of Licensee Data.** As between the Parties, Licensee owns all right, title and interest in and to the Licensee Data. Licensee grants Licensor a non-exclusive license during the Term to access and use the Licensee Data solely as necessary to provide the Support Services, perform services under any Statement of Work and otherwise perform its obligations under this Agreement.

**6.2 Aggregated Data.** Licensor may compile anonymized and aggregated performance and diagnostic statistics derived from the operation of the Licensed Software ("**Aggregated Data**") for the purposes of improving and supporting the Licensed Software, provided that Aggregated Data does not identify Licensee, any Licensed Site, any customer of Licensee or any individual, and cannot reasonably be used to do so.

**6.3 Data Processing Addendum.** To the extent Licensor processes any Personal Data on behalf of Licensee in connection with this Agreement, the Parties shall comply with the Data Processing Addendum, which is incorporated into this Agreement by reference.

**6.4 Security.** Licensor shall maintain administrative, physical and technical safeguards designed to protect the security, confidentiality and integrity of Licensee Data in Licensor's possession or control, in accordance with the Data Processing Addendum and industry standards applicable to operational technology and industrial control software.

**6.5 Remote Access.** Any remote access by Licensor to Licensee's systems or to the Licensed Software installed at a Licensed Site shall be conducted only through secure connections approved by Licensee, using multi-factor authentication, and only to the extent required to provide Support Services or perform services under a Statement of Work. Licensor shall log all remote access sessions and make those logs available to Licensee on request.

**6.6 Return and Deletion.** Upon expiration or termination of this Agreement, and upon Licensee's written request, Licensor shall return or delete Licensee Data in its possession or control in accordance with the Data Processing Addendum.

## 7. SUPPORT AND MAINTENANCE

**7.1 Support Services.** During the Term and subject to Licensee's payment of the Annual License Fee, Licensor shall provide the following Support Services for the Licensed Software at the Licensed Sites:

(a) access to Licensor's technical support center by telephone, email and online portal, twenty-four (24) hours a day, seven (7) days a week, for the reporting of Severity 1 Defects, and during Licensor's standard support hours of 7:00 a.m. to 7:00 p.m. Eastern Time on Business Days for all other matters;

(b) diagnosis and correction of Defects in accordance with Sections 7.2 and 7.3;

(c) provision of all Updates and Upgrades promptly after they are made generally available; and

(d) reasonable technical guidance on the installation, configuration and operation of the Licensed Software.

**7.2 Defect Reporting and Classification.** Licensee may report a Defect to Licensor's support center by any of the means described in Section 7.1(a). Upon receipt of a report, Licensor shall assign the Defect a severity level in accordance with the definitions set out in Section 1.1, acting reasonably and taking into account Licensee's description of the Defect and its operational impact. Licensee may request that Licensor reclassify a Defect, and the Parties shall cooperate in good faith to agree on the appropriate classification.

**7.3 Response and Resolution Commitments.** Licensor shall respond to, and use commercially reasonable efforts to resolve, Defects within the following time periods, measured from Licensee's report of the Defect:

| Severity | Initial Response | Target Workaround | Target Resolution |
|---|---|---|---|
| Severity 1 Defect | 4 hours | 12 hours | 72 hours |
| Severity 2 Defect | 1 Business Day | 5 Business Days | 30 days |
| Severity 3 Defect | 3 Business Days | Next scheduled Update | Next scheduled Update |

For a Severity 1 Defect, Licensor shall (a) dedicate qualified engineering personnel to work continuously, twenty-four (24) hours a day, until a workaround restoring automated cooling control at the affected Licensed Site is implemented, (b) provide Licensee with status updates at least every two (2) hours until a workaround is implemented, and (c) where remote diagnosis is insufficient and Licensee so requests, dispatch qualified personnel to the affected Licensed Site. Licensor's failure to meet the four (4) hour initial response commitment for a Severity 1 Defect shall entitle Licensee to Service Credits in accordance with Section 7.4.

**7.4 Service Credits.** If Licensor fails to meet the initial response commitment or the target workaround time for a Severity 1 Defect set out in Section 7.3, Licensee shall be entitled to a service credit ("**Service Credit**") equal to five percent (5%) of the monthly equivalent of the Annual License Fee for each full or partial hour by which Licensor exceeds the applicable commitment, up to a maximum in any calendar month of fifty percent (50%) of the monthly equivalent of the Annual License Fee. Service Credits shall be applied against the next invoice for the Annual License Fee or, if no further invoice will be issued, paid to Licensee within thirty (30) days. Licensee must request Service Credits in writing within sixty (60) days after the end of the month in which the failure occurred.

**7.5 Exclusions.** Licensor shall have no obligation to provide Support Services for Defects to the extent caused by (a) modifications to the Licensed Software not made or authorized by Licensor, (b) use of the Licensed Software other than in accordance with the Documentation, (c) hardware, sensors or third-party systems not meeting the minimum requirements stated in the Documentation, or (d) Licensee's failure to install an Update that Licensor has made available and recommended in writing, where installing that Update would have avoided the Defect.

**7.6 Supported Versions.** Licensor shall support the current release of the Licensed Software and the immediately preceding major release for not less than twenty-four (24) months after the general availability of the subsequent major release.

**7.7 Quality Agreement.** The Parties shall comply with the Quality Agreement in connection with the testing, release, validation and change control of the Licensed Software and the handling of Defects.

## 8. WARRANTIES

**8.1 Mutual Warranties.** Each Party represents and warrants to the other that (a) it is duly organized, validly existing and in good standing under the laws of its jurisdiction of organization; (b) it has full power and authority to enter into and perform this Agreement; (c) the execution and performance of this Agreement have been duly authorized by all necessary corporate or limited liability company action; and (d) this Agreement constitutes its legal, valid and binding obligation, enforceable in accordance with its terms.

**8.2 Performance Warranty.** Licensor warrants that, during the Term, the Licensed Software will perform in material conformity with the Documentation. Licensee's remedies for breach of this warranty are for Licensor to correct the nonconformity in accordance with Section 7 and, if Licensor is unable to correct a material nonconformity within sixty (60) days after Licensee's written notice, for Licensee to terminate this Agreement as to the affected Licensed Site and to receive a pro rata refund of prepaid Annual License Fees attributable to that Licensed Site for the remainder of the then-current contract year.

**8.3 Malicious Code.** Licensor warrants that the Licensed Software, as delivered by Licensor, will not contain any virus, worm, Trojan horse, time bomb, back door, drop-dead device or other code designed to disable, damage or permit unauthorized access to any system, equipment or data, other than license keys and usage-control mechanisms disclosed in the Documentation.

**8.4 Services Warranty.** Licensor warrants that all services under this Agreement and each Statement of Work will be performed in a professional and workmanlike manner by appropriately qualified personnel, consistent with generally accepted industry standards. Licensee shall notify Licensor of any breach of this warranty within ninety (90) days after performance of the relevant services, and Licensor shall re-perform the nonconforming services at no additional charge.

**8.5 Compliance with Laws.** Each Party shall comply with all laws and regulations applicable to its performance under this Agreement, including applicable export control and sanctions laws.

**8.6 Third-Party Components.** Licensor warrants that it has all rights necessary to distribute the Third-Party Components as part of the Licensed Software and that the use of Third-Party Components in accordance with this Agreement will not subject the Licensed Software or Licensee to any open-source license obligation requiring the disclosure or licensing of Licensee's proprietary software.

**8.7 Disclaimer.** EXCEPT AS EXPRESSLY SET OUT IN THIS AGREEMENT, NEITHER PARTY MAKES ANY OTHER WARRANTY, EXPRESS, IMPLIED OR STATUTORY, AND EACH PARTY SPECIFICALLY DISCLAIMS ALL IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE AND NON-INFRINGEMENT, AND ANY WARRANTIES ARISING FROM COURSE OF DEALING OR USAGE OF TRADE. LICENSOR DOES NOT WARRANT THAT THE LICENSED SOFTWARE WILL OPERATE WITHOUT INTERRUPTION OR ERROR.

## 9. CONFIDENTIALITY

**9.1 Definition.** "**Confidential Information**" means all non-public information disclosed by or on behalf of one Party (the "**Disclosing Party**") to the other Party (the "**Receiving Party**"), whether orally, visually or in writing, that is designated as confidential or that a reasonable person would understand to be confidential given the nature of the information and the circumstances of disclosure. Licensor's Confidential Information includes the Licensed Software and the Documentation. Licensee's Confidential Information includes the Licensee Data, the layouts, capacities and configurations of the Licensed Sites, and information concerning Licensee's customers.

**9.2 Exclusions.** Confidential Information does not include information that (a) is or becomes generally available to the public through no fault of the Receiving Party; (b) was known to the Receiving Party without restriction before receipt from the Disclosing Party; (c) is received by the Receiving Party from a third party without restriction and without breach of any obligation owed to the Disclosing Party; or (d) is independently developed by the Receiving Party without use of or reference to the Disclosing Party's Confidential Information.

**9.3 Obligations.** The Receiving Party shall (a) use the Disclosing Party's Confidential Information only to exercise its rights and perform its obligations under this Agreement; (b) not disclose the Disclosing Party's Confidential Information to any person other than its and its Affiliates' employees, officers, directors, contractors and professional advisers who need to know it for those purposes and who are bound by confidentiality obligations no less protective than those in this Section 9; and (c) protect the Disclosing Party's Confidential Information using at least the same degree of care it uses to protect its own confidential information of a similar nature, and in no event less than reasonable care.

**9.4 Compelled Disclosure.** The Receiving Party may disclose Confidential Information to the extent required by law, regulation or order of a court or governmental authority, provided that, to the extent legally permitted, the Receiving Party gives the Disclosing Party prompt written notice of the requirement and reasonable assistance, at the Disclosing Party's expense, in seeking a protective order or other appropriate remedy, and discloses only the portion of the Confidential Information that it is legally required to disclose.

**9.5 Return or Destruction.** Upon expiration or termination of this Agreement, or upon the Disclosing Party's written request, the Receiving Party shall promptly return or destroy the Disclosing Party's Confidential Information, except that the Receiving Party may retain copies to the extent required by law or held in routine backup systems, which shall remain subject to this Section 9 for so long as they are retained.

**9.6 Duration.** The obligations in this Section 9 continue during the Term and for five (5) years after its expiration or termination, except that obligations relating to trade secrets continue for so long as the information remains a trade secret under applicable law.

**9.7 Equitable Relief.** Each Party acknowledges that unauthorized use or disclosure of the other Party's Confidential Information may cause irreparable harm for which monetary damages would be an inadequate remedy. The Disclosing Party is entitled to seek injunctive or other equitable relief to prevent or restrain any such use or disclosure, in addition to any other remedy available to it.

## 10. LIMITATION OF LIABILITY

**10.1 Exclusion of Consequential Damages.** EXCEPT AS PROVIDED IN SECTION 10.4, IN NO EVENT SHALL EITHER PARTY BE LIABLE TO THE OTHER PARTY FOR ANY INDIRECT, INCIDENTAL, CONSEQUENTIAL, SPECIAL, EXEMPLARY OR PUNITIVE DAMAGES, OR FOR ANY LOSS OF PROFITS, REVENUE, BUSINESS OR GOODWILL, ARISING OUT OF OR RELATING TO THIS AGREEMENT, HOWEVER CAUSED AND UNDER ANY THEORY OF LIABILITY, EVEN IF THE PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF THOSE DAMAGES.

**10.2 Basis of the Bargain.** The Parties acknowledge that the Fees reflect the allocation of risk set out in this Section 10 and that neither Party would have entered into this Agreement without these limitations on liability.

**10.3 Cap on Liability.** EXCEPT AS PROVIDED IN SECTION 10.4, EACH PARTY'S TOTAL CUMULATIVE LIABILITY ARISING OUT OF OR RELATING TO THIS AGREEMENT AND ALL STATEMENTS OF WORK, WHETHER IN CONTRACT, TORT (INCLUDING NEGLIGENCE), STRICT LIABILITY OR OTHERWISE, SHALL NOT EXCEED THE FEES PAID OR PAYABLE IN THE TWELVE (12) MONTHS PRECEDING THE CLAIM.

**10.4 Exclusions.** The limitations in Sections 10.1 and 10.3 do not apply to:

(a) a Party's obligations under Section 11 (Indemnification);

(b) any indemnity set out in a Statement of Work;

(c) Licensor's breach of the Data Processing Addendum;

(d) a Party's breach of Section 9 (Confidentiality), other than with respect to Licensee Data;

(e) a Party's gross negligence, willful misconduct or fraud; or

(f) Licensee's obligation to pay Fees properly due under this Agreement.

**10.5 Service Credits.** Service Credits paid or credited under Section 7.4 shall count toward, and shall not be excluded from, the cap in Section 10.3.

## 11. INDEMNIFICATION

**11.1 Licensor Indemnity.** Licensor shall defend Licensee, its Affiliates and their respective officers, directors, managers, employees and agents (the "**Licensee Indemnitees**") from and against any claim, suit or proceeding brought by a third party alleging that the Licensed Software, or Licensee's use of it in accordance with this Agreement, infringes, misappropriates or violates any Intellectual Property Right of that third party (an "**IP Claim**"), and shall indemnify the Licensee Indemnitees against all damages, settlements, costs and expenses (including reasonable attorneys' fees) finally awarded against them or agreed by Licensor in settlement of an IP Claim.

**11.2 Mitigation.** If the Licensed Software becomes, or in Licensor's reasonable opinion is likely to become, the subject of an IP Claim, Licensor may, at its option and expense, (a) procure for Licensee the right to continue using the Licensed Software; (b) modify the Licensed Software so that it becomes non-infringing without material loss of functionality; or (c) replace the Licensed Software with functionally equivalent non-infringing software. If none of those options is commercially reasonable, Licensor may terminate the license as to the affected Licensed Software on written notice and refund to Licensee all prepaid Fees attributable to the period after termination.

**11.3 Exclusions.** Licensor shall have no obligation under Section 11.1 to the extent an IP Claim arises from (a) modifications to the Licensed Software not made or authorized by Licensor; (b) combination of the Licensed Software with products, data or processes not supplied or specified by Licensor, where the IP Claim would not have arisen but for that combination; or (c) Licensee's continued use of an infringing version after Licensor has made available a non-infringing Update at no additional charge and notified Licensee in writing that the Update is required to avoid infringement.

**11.4 Licensee Indemnity.** Licensee shall defend Licensor, its Affiliates and their respective officers, directors, employees and agents from and against any claim, suit or proceeding brought by a third party arising from Licensee's use of the Licensed Software in breach of Section 3.1, and shall indemnify them against all damages, settlements, costs and expenses (including reasonable attorneys' fees) finally awarded against them or agreed by Licensee in settlement of any such claim.

**11.5 Procedure.** The indemnified Party shall (a) give the indemnifying Party prompt written notice of the claim, provided that any delay in notice relieves the indemnifying Party of its obligations only to the extent it is materially prejudiced by the delay; (b) give the indemnifying Party sole control of the defense and settlement of the claim, provided that the indemnifying Party shall not settle any claim in a manner that imposes any obligation on, or admits fault by, the indemnified Party without the indemnified Party's prior written consent, not to be unreasonably withheld; and (c) provide reasonable cooperation at the indemnifying Party's expense. The indemnified Party may participate in the defense with counsel of its choice at its own expense.

**11.6 Exclusive Remedy.** This Section 11 sets out the indemnified Party's exclusive remedy, and the indemnifying Party's entire liability, with respect to IP Claims.

## 12. TERM AND TERMINATION

**12.1 Initial Term.** This Agreement commences on the Effective Date and, unless terminated earlier in accordance with this Section 12, continues for three (3) years from the Effective Date (the "**Initial Term**").

**12.2 Renewal.** Upon the expiration of the Initial Term, this Agreement shall automatically renew for successive five (5) year Renewal Terms (each a "**Renewal Term**"), unless either Party delivers written notice of non-renewal to the other Party during the thirty (30) day period ending one hundred eighty (180) days before the expiration of the Initial Term or the then-current Renewal Term, as applicable. A notice of non-renewal delivered before the commencement of, or after the end of, that thirty (30) day period shall be ineffective. Each Renewal Term shall be on the terms of this Agreement then in effect.

**12.3 Termination for Breach.** Either Party may terminate this Agreement, or any Statement of Work, on written notice if the other Party materially breaches this Agreement or that Statement of Work and fails to cure the breach within thirty (30) days after receiving written notice describing the breach in reasonable detail, or within ten (10) days in the case of non-payment of undisputed Fees.

**12.4 Termination for Insolvency.** Either Party may terminate this Agreement on written notice if the other Party (a) becomes insolvent or admits in writing its inability to pay its debts as they become due; (b) makes a general assignment for the benefit of creditors; (c) becomes the subject of any voluntary or involuntary proceeding under any bankruptcy or insolvency law, which, if involuntary, is not dismissed within sixty (60) days; or (d) has a receiver, trustee or similar officer appointed over all or substantially all of its assets.

**12.5 Termination for Repeated Severity 1 Defects.** Licensee may terminate this Agreement as to any Licensed Site on written notice if three (3) or more Severity 1 Defects occur at that Licensed Site within any rolling ninety (90) day period, in which case Licensor shall refund to Licensee the prepaid Annual License Fees attributable to that Licensed Site for the period following termination.

**12.6 Effect of Termination.** Upon expiration or termination of this Agreement: (a) all licenses granted under this Agreement terminate, except as provided in Section 12.7; (b) Licensee shall cease using the Licensed Software and, within thirty (30) days, return or destroy all copies in its possession or control and certify that it has done so; (c) Licensee shall pay all Fees accrued and unpaid as of the effective date of termination; and (d) each Party shall return or destroy the other Party's Confidential Information in accordance with Section 9.5.

**12.7 Transition Assistance.** Because the Licensed Software controls cooling infrastructure supporting live data center operations, upon expiration or any termination of this Agreement other than termination by Licensor under Section 12.3 for Licensee's non-payment, Licensor shall, at Licensee's written request, continue to license the Licensed Software and provide Support Services at the affected Licensed Sites for a transition period of up to one hundred eighty (180) days, at the Fees in effect immediately before expiration or termination, pro-rated for the transition period, and shall provide reasonable assistance, at Licensor's then-current professional services rates, to enable the orderly migration of cooling control to a successor system. During the transition period, the terms of this Agreement continue to apply.

**12.8 Survival.** Sections 1, 3.1, 5 (as to amounts accrued), 6.6, 9, 10, 11, 12.6, 12.7, 12.8, 13 and 15, and any other provision that by its nature is intended to survive, survive the expiration or termination of this Agreement.

## 13. INTELLECTUAL PROPERTY

**13.1 Licensor Materials.** Licensor retains all right, title and interest in and to the Licensed Software, the Documentation, Licensor's pre-existing materials, all Updates and Upgrades, and all modifications, enhancements and derivative works of any of them, whether made by Licensor alone or jointly with Licensee, together with all Intellectual Property Rights in them.

**13.2 Licensee Materials.** Licensee retains all right, title and interest in and to the Licensee Data, its pre-existing materials, its facility designs, drawings and engineering specifications, and all Intellectual Property Rights in them.

**13.3 Deliverables.** Unless a Statement of Work provides otherwise, any site-specific configuration files, sequences of operation, reports and documentation prepared by Licensor exclusively for Licensee under a Statement of Work ("**Site Deliverables**") shall become the property of Licensee upon payment in full of the Fees for the relevant services, excluding any Licensor pre-existing materials or generally applicable tools, templates or know-how embedded in them, which Licensor licenses to Licensee for use with the Licensed Software during the Term and any transition period under Section 12.7.

**13.4 Feedback.** If Licensee provides Licensor with suggestions or feedback regarding the Licensed Software, Licensor may use that feedback without restriction or obligation, provided that Licensor does not disclose Licensee's Confidential Information or identify Licensee as the source.

**13.5 Source Code Escrow.** Within sixty (60) days after the Effective Date, Licensor shall deposit the source code of the Licensed Software, together with build instructions and related technical materials sufficient to enable a reasonably skilled programmer to maintain and compile it, with a recognized independent escrow agent under a three-party escrow agreement on the escrow agent's standard terms. Licensor shall update the deposit within thirty (30) days after each Upgrade. The release conditions shall include Licensor's insolvency, Licensor's cessation of business in the ordinary course, and Licensor's discontinuation of support for the Licensed Software during the Term. Upon release, Licensee may use the source code solely to support and maintain the Licensed Software for its use at the Licensed Sites in accordance with this Agreement.

## 14. INSURANCE

**14.1 Licensor Insurance.** During the Term and for two (2) years thereafter, Licensor shall maintain, with insurers rated A- VII or better by A.M. Best, the following insurance: (a) commercial general liability insurance with limits of not less than $2,000,000 per occurrence and $4,000,000 in the aggregate; (b) technology errors and omissions insurance, including network security and privacy liability, with limits of not less than $10,000,000 per claim and in the aggregate; (c) workers' compensation insurance at statutory limits and employer's liability insurance with limits of not less than $1,000,000 per accident; and (d) commercial automobile liability insurance with a combined single limit of not less than $1,000,000.

**14.2 Licensee Insurance.** During the Term, Licensee shall maintain commercial general liability insurance with limits of not less than $2,000,000 per occurrence and $4,000,000 in the aggregate, workers' compensation insurance at statutory limits, and employer's liability insurance with limits of not less than $1,000,000 per accident.

**14.3 Certificates.** Each Party shall provide the other with certificates of insurance evidencing the coverage required by this Section 14 upon execution of this Agreement and upon renewal of each policy, and shall give the other Party at least thirty (30) days' prior written notice of any cancellation or material reduction in coverage.

## 15. GENERAL

**15.1 Governing Law.** This Agreement and any dispute arising out of or relating to it, whether in contract, tort or otherwise, shall be governed by and construed in accordance with the laws of the State of Delaware, without regard to its conflict-of-laws principles. The United Nations Convention on Contracts for the International Sale of Goods and the Uniform Computer Information Transactions Act, in any form enacted, do not apply to this Agreement.

**15.2 Dispute Resolution.** The Parties shall attempt in good faith to resolve any dispute arising out of or relating to this Agreement by escalation to senior executives of each Party with authority to settle the dispute. Either Party may initiate escalation by written notice. If the dispute is not resolved within thirty (30) days after that notice, either Party may pursue any remedy available to it under Section 15.3. Nothing in this Section 15.2 prevents a Party from seeking urgent injunctive or other equitable relief at any time.

**15.3 Jurisdiction.** Each Party irrevocably submits to the exclusive jurisdiction of the state and federal courts located in New Castle County, Delaware, for any action arising out of or relating to this Agreement, and waives any objection to venue in those courts. EACH PARTY WAIVES ITS RIGHT TO A JURY TRIAL IN ANY ACTION ARISING OUT OF OR RELATING TO THIS AGREEMENT.

**15.4 Order of Precedence.** This Agreement, the Quality Agreement, the Data Processing Addendum, each Statement of Work and each amendment to this Agreement are intended to be read together. In the event of any conflict or inconsistency among them, the following order of precedence applies: Amendments; Quality Agreement (defect classification only); Agreement; DPA; Statements of Work. Accordingly, the Quality Agreement prevails over this Agreement as to defect classification, and in all other respects ranks below the DPA and Statements of Work for purposes of this Section 15.4.

**15.5 Notices.** All notices under this Agreement shall be in writing and shall be deemed given (a) when delivered personally; (b) one (1) Business Day after deposit with a nationally recognized overnight courier, with written confirmation of delivery; or (c) when sent by email, provided that a copy is sent on the same day by one of the methods in clauses (a) or (b). Notices shall be addressed as follows, or to such other address as a Party designates by notice:

If to Licensor:
Glorond Controls, Inc.
4100 Meridian Park Drive, Suite 300
Wilmington, Delaware 19803
Attention: General Counsel
Email: legal@glorondcontrols.com

If to Licensee:
Draigair Thermal Services, LLC
1850 Cascade Commerce Way
Reston, Virginia 20190
Attention: Chief Legal Officer
Email: contracts@draigairthermal.com

**15.6 Assignment.** Neither Party may assign or transfer this Agreement, in whole or in part, without the prior written consent of the other Party, not to be unreasonably withheld, conditioned or delayed, except that either Party may assign this Agreement without consent to an Affiliate or to a successor in connection with a merger, acquisition, corporate reorganization or sale of all or substantially all of its assets or of the business to which this Agreement relates, provided that the assignee agrees in writing to be bound by this Agreement and, in the case of an assignment by Licensee, the assignee is not a direct competitor of Licensor. Any purported assignment in violation of this Section 15.6 is void. This Agreement binds and benefits the Parties and their permitted successors and assigns.

**15.7 Subcontracting.** Licensor may subcontract the performance of services under a Statement of Work to qualified subcontractors with Licensee's prior written consent, not to be unreasonably withheld. Licensor remains responsible for the performance of its subcontractors as if the services were performed by Licensor. Any engagement of a sub-processor of Personal Data is subject to the Data Processing Addendum.

**15.8 Force Majeure.** Neither Party is liable for any failure or delay in performing its obligations (other than payment obligations) to the extent caused by events beyond its reasonable control, including acts of God, flood, fire, earthquake, epidemic, war, terrorism, civil unrest, governmental action, labor disputes not involving the affected Party's own employees, or failures of public utilities or telecommunications networks (a "**Force Majeure Event**"). The affected Party shall promptly notify the other Party, use commercially reasonable efforts to mitigate the effects of the Force Majeure Event and resume performance as soon as practicable. A Force Majeure Event does not excuse Licensor from implementing its business continuity and disaster recovery procedures or from responding to Severity 1 Defects to the extent reasonably possible. If a Force Majeure Event prevents a Party's performance of a material obligation for more than sixty (60) consecutive days, the other Party may terminate the affected Statement of Work on written notice.

**15.9 Amendment and Waiver.** This Agreement may be amended only by a written instrument that expressly refers to this Agreement and is signed by authorized representatives of both Parties. No waiver of any provision of this Agreement is effective unless in writing and signed by the waiving Party. No failure or delay in exercising any right operates as a waiver of that right, and no single or partial exercise of any right precludes any further exercise of it.

**15.10 Severability.** If any provision of this Agreement is held invalid, illegal or unenforceable in any respect, that provision shall be enforced to the maximum extent permissible and the remaining provisions shall continue in full force and effect.

**15.11 Independent Contractors.** The Parties are independent contractors. Nothing in this Agreement creates a partnership, joint venture, agency, fiduciary or employment relationship between the Parties. Neither Party has authority to bind the other.

**15.12 No Third-Party Beneficiaries.** Except for the Licensee Indemnitees and the persons entitled to indemnification under Section 11.4, who are intended third-party beneficiaries of Section 11, this Agreement is for the sole benefit of the Parties and their permitted successors and assigns, and nothing in it confers any right, benefit or remedy on any other person.

**15.13 Publicity.** Neither Party shall use the name, logo or trademarks of the other Party, or disclose the existence or terms of this Agreement, in any press release, advertising or marketing materials without the other Party's prior written consent, except that Licensor may identify Licensee by name as a licensee of the Licensed Software in customer lists after obtaining Licensee's written approval of the form of identification.

**15.14 Export Compliance.** Licensee shall not export, re-export or transfer the Licensed Software except in compliance with the U.S. Export Administration Regulations, sanctions administered by the U.S. Department of the Treasury's Office of Foreign Assets Control and all other applicable export control laws.

**15.15 Bankruptcy Code Section 365(n).** All licenses granted under this Agreement are, for purposes of Section 365(n) of the United States Bankruptcy Code, licenses of rights to "intellectual property" as defined in that Code. Licensee, as a licensee of those rights, may fully exercise all of its rights and elections under the Bankruptcy Code.

**15.16 Remedies Cumulative.** Except as expressly provided in this Agreement, the rights and remedies provided in this Agreement are cumulative and are in addition to any other rights and remedies available at law or in equity.

**15.17 Counterparts and Electronic Signatures.** This Agreement may be executed in counterparts, each of which is deemed an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and recognized electronic signature platforms, are binding to the same extent as original signatures.

**15.18 Construction.** This Agreement has been negotiated by the Parties and their respective counsel and shall be interpreted fairly in accordance with its terms, without any strict construction in favor of or against either Party.

IN WITNESS WHEREOF, the Parties have caused this Agreement to be executed by their duly authorized representatives as of the Effective Date.

**GLORON D CONTROLS, INC.**

By: ______________________________
Name: Theodora V. Marchetti
Title: Chief Executive Officer
Date: March 1, 2024

**DRAIGAIR THERMAL SERVICES, LLC**

By: ______________________________
Name: Callum R. Ashdown
Title: President and Chief Operating Officer
Date: March 1, 2024