**VAMUX SOFTWARE, INC.**
2200 Brandywine Parkway, Suite 410
Wilmington, Delaware 19803

May 1, 2025

**Rilesk Linen Services, Inc.**
1150 Key Industrial Drive
Baltimore, Maryland 21226
Attention: Chief Financial Officer, with a copy to the General Counsel

**Re: VamuxRoute Integration with Licensee's Automated Chemical Dosing Systems (Side Letter)**

Ladies and Gentlemen:

We refer to the Software License Agreement dated as of May 1, 2025 (the **"License Agreement"**) between Vamux Software, Inc. (**"Licensor"**) and Rilesk Linen Services, Inc. (**"Licensee"**). Under the License Agreement, Licensor licenses its VamuxRoute plant and route management software platform to Licensee for use at Licensee's Facilities.

During negotiation of the License Agreement, Licensee asked Licensor to connect the Software to the automated chemical dosing systems installed in the wash aisles of Licensee's industrial laundry plants. Licensee wants production data from the Software to be used to select wash formulas, and dosing event data from those systems to flow back into the Software for production reporting. Licensor has agreed to provide that integration on the terms of this letter (this **"Side Letter"**).

Capitalized terms used but not defined in this Side Letter have the meanings given in the License Agreement. References to Sections are to sections of the License Agreement, and references to paragraphs are to paragraphs of this Side Letter, unless otherwise stated.

## 1. Definitions

In this Side Letter:

1.1 **"Dosing Data"** means all data, parameters and instructions that Licensee or its Authorized Users supply to the Dosing Integration, or cause to be supplied to it. This includes:

(a) wash formula identifiers and formula-to-classification mappings;

(b) chemical product identifiers, concentrations and injection volumes;

(c) pump calibration values, flow-meter factors and titration settings;

(d) load weights, soil classifications and linen category codes; and

(e) water temperature, pH and cycle-time setpoints.

1.2 **"Dosing Integration"** means the software connector, application programming interface configuration, data mapping tables and related middleware that Licensor develops and maintains under this Side Letter. It enables the Software to exchange data with the Dosing Systems as described in paragraph 2.

1.3 **"Dosing Systems"** means the automated chemical dosing controllers, pump stations, flow meters and associated controller software that are installed in the wash aisles of the Facilities. These are owned, leased or operated by or for Licensee, and they meter and inject detergents, alkalis, bleaches, sours, softeners and other laundry chemicals into tunnel washers and washer-extractors.

1.4 **"Dosing Vendor"** means any third party that supplies, leases, services or remotely monitors any Dosing System or any chemical product dispensed through a Dosing System on Licensee's behalf.

1.5 **"Go-Live Date"** means, for each Facility, the date on which the Dosing Integration is placed into production use at that Facility following acceptance under paragraph 5.

1.6 **"Integration Claims"** means any Third-Party Claim arising out of or relating to Dosing Data that Licensee or its Authorized Users supply to the Dosing Integration. This includes any Third-Party Claim by a customer of Licensee, an employee or patient of such a customer, a hotel guest, a Dosing Vendor, a governmental authority or any other person alleging:

(a) damage to, discoloration of, premature wear of or loss of linens, uniforms or other textiles;

(b) chemical burns, dermatitis, respiratory irritation or other bodily injury, illness or exposure attributable to chemical residues in processed textiles or to chemical release at a Facility;

(c) failure of processed healthcare linens to meet applicable hygienic, disinfection or accreditation standards; or

(d) violation of any environmental, wastewater discharge, occupational safety or chemical handling law.

1.7 **"Integration Specification"** means the written technical specification for the Dosing Integration that the Parties prepare and approve under paragraph 2.3, as updated from time to time in accordance with paragraph 7.

## 2. The Dosing Integration

2.1 **Scope.** Licensor shall design, develop, configure, test, deploy and maintain the Dosing Integration. The Dosing Integration shall enable the following data flows:

(a) **Outbound.** The Software transmits Dosing Data to the Dosing Systems so that, as each load is staged in the wash aisle, the Dosing System receives the wash formula assigned to that load's soil classification and linen category code, together with the load weight recorded in the Software.

(b) **Inbound.** The Dosing Systems transmit dosing event records to the Software. These records include formula executed, chemical volumes injected, cycle start and end times, alarms and fault codes. The Software receives them and associates them with the corresponding production records in the VamuxRoute Plant Production module.

(c) **Reporting.** The VamuxRoute Analytics module displays chemical consumption per pound processed, formula compliance, rewash correlation and dosing alarm history, by Facility, shift and linen category.

2.2 **Role of the Dosing Integration.** The Dosing Integration transmits and receives data. The Dosing Systems remain responsible for metering, mixing and injecting chemicals and for all safety interlocks, alarms and shut-offs on the Dosing Systems. The Dosing Integration shall not override any local safety interlock, emergency stop or manual control on any Dosing System.

2.3 **Integration Specification.** Within thirty (30) days after the date of this Side Letter, Licensor shall deliver a draft Integration Specification to Licensee. The draft shall describe:

(a) the data fields, formats, units of measure and validation rules for each data flow in paragraph 2.1;

(b) the communication protocols, polling or messaging intervals, and error-handling and retry logic;

(c) the formula mapping tables and the procedure for creating and modifying them;

(d) the network architecture and security controls at each Facility; and

(e) the acceptance test scripts for each Facility.

Licensee shall review the draft and provide written comments within fifteen (15) business days after delivery. The Parties shall work in good faith to finalize the Integration Specification within fifteen (15) business days after Licensee's comments are received.

2.4 **Dosing System Compatibility.** Licensee shall provide Licensor, or procure that each Dosing Vendor provides to Licensor, the interface documentation, controller software versions, test credentials and on-site access that Licensor reasonably requires to build and test the Dosing Integration for each model of Dosing System in use at the Facilities. If a Dosing System model does not expose a documented data interface, the Parties shall agree in writing on an alternative approach before Licensor is required to integrate that model.

2.5 **Rollout.** Licensor shall deploy the Dosing Integration at the Facilities in the sequence and on the target schedule set out in the Integration Specification. The target schedule is an estimate only. Licensor shall promptly notify Licensee of any anticipated delay and its cause.

2.6 **Professional Services.** Any implementation, configuration, data migration or training services relating to the Dosing Integration that are not described in this Side Letter shall be performed under a Statement of Work in accordance with Section 3.2. They shall be charged at the rates stated in that Statement of Work.

## 3. Indemnification

3.1 **Licensee Indemnity.** Licensee shall defend Licensor, its Affiliates and their respective officers, directors and employees against any Integration Claims. Licensee shall indemnify and hold them harmless from all Losses finally awarded against them, or agreed in a settlement approved by Licensee, arising from any Integration Claims.

3.2 **Characterization.** The obligations of Licensee under paragraph 3.1 constitute indemnification obligations of Licensee under Section 10.2 of the License Agreement. Section 10.5 of the License Agreement applies to the defense and settlement of every Integration Claim.

3.3 **Exceptions.** Licensee has no obligation under paragraph 3.1 to the extent an Integration Claim arises from either of the following:

(a) Licensor's failure to transmit Dosing Data to the Dosing Systems in the form in which Licensee supplied it, where the failure results from a defect in the Dosing Integration that Licensor has not corrected in accordance with paragraph 6.2; or

(b) the gross negligence, fraud or willful misconduct of Licensor or its subcontractors.

3.4 **Notice of Incidents.** Each Party shall notify the other Party in writing promptly, and in any event within five (5) business days, after it receives written notice of any Integration Claim or of any incident at a Facility that it reasonably expects to give rise to an Integration Claim. The notice shall include a reasonably detailed description of the incident and copies of any written demand or pleading received.

3.5 **Cooperation.** In connection with any Integration Claim, Licensor shall preserve and, on request, provide to Licensee the dosing event records, integration logs, error reports and audit trails held in the Software that relate to the incident. Licensee shall pay Licensor's reasonable costs of providing this assistance at Licensor's then-current professional services rates.

## 4. Licensee Responsibilities

4.1 **Dosing Data.** Licensee is responsible for the selection, accuracy, completeness and suitability of all Dosing Data. This includes:

(a) the wash formulas assigned to each soil classification and linen category;

(b) chemical concentrations and injection volumes; and

(c) the calibration of pumps and flow meters on the Dosing Systems.

Licensee shall ensure that each wash formula supplied to the Dosing Integration has been approved by a qualified Licensee wash process manager, or by the applicable Dosing Vendor, before it is placed into production use.

4.2 **Dosing Systems.** Licensee is responsible for the installation, operation, maintenance, calibration, inspection and repair of the Dosing Systems. Licensee is also responsible for the chemical products dispensed through them, and for compliance with the instructions and safety data sheets of each Dosing Vendor and chemical manufacturer.

4.3 **Formula Changes.** Licensee shall make changes to formula mapping tables and other Dosing Data in the Software only through Authorized Users holding the "Dosing Administrator" role. Licensee shall maintain a written log of each change, identifying the Authorized User who made it, the date and the reason. Licensee shall restrict the Dosing Administrator role to personnel trained in Licensee's wash process procedures.

4.4 **Network.** Licensee shall provide and maintain, at each Facility, a segregated network connection between the Dosing Systems and the Software that meets the security controls in the Integration Specification. Licensee shall not connect the Dosing Systems to the Software through any unsecured or publicly accessible network segment.

4.5 **Dosing Vendor Arrangements.** Licensee shall obtain from each Dosing Vendor any consents, interface licenses or authorizations required for the Dosing Integration to exchange data with that Dosing Vendor's equipment and controller software. Licensee shall bear any fees a Dosing Vendor charges for doing so. Licensor is not a party to, and has no obligations under, any agreement between Licensee and a Dosing Vendor.

4.6 **Manual Fallback.** Licensee shall maintain at each Facility written procedures and trained personnel sufficient to operate the Dosing Systems in local or manual mode whenever the Dosing Integration is unavailable.

## 5. Testing and Acceptance

5.1 **Testing.** Before deploying the Dosing Integration at a Facility, Licensor shall test it in the non-production test instance provisioned under Section 3.1, using the acceptance test scripts in the Integration Specification. Licensor shall also perform a supervised on-site test at that Facility during a production period agreed with Licensee.

5.2 **Acceptance.** Licensor shall notify Licensee in writing when the Dosing Integration is ready for acceptance at a Facility and shall deliver the related test results. Licensee shall have ten (10) business days after receipt of the notice to confirm that the Dosing Integration has passed the acceptance test scripts for that Facility, or to deliver a written notice describing in reasonable detail any material failure to pass them. If Licensee delivers a failure notice, Licensor shall correct the failure and resubmit the Dosing Integration for acceptance, and this paragraph 5.2 shall apply again. If Licensee does not respond within the ten (10) business day period, the Dosing Integration is deemed accepted for that Facility.

5.3 **Validation.** Testing, release and production deployment of the Dosing Integration are subject to the validation and release testing requirements of the Quality Agreement, as they apply to the Software.

## 6. Support and Service Levels

6.1 **Support.** From the Go-Live Date at each Facility, the Dosing Integration forms part of the Software for purposes of Section 5. Licensor shall support it in accordance with the Service Level Schedule.

6.2 **Integration Defects.** If the Dosing Integration fails to transmit or receive data in accordance with the Integration Specification, Licensor shall respond to and resolve the failure in accordance with the Service Level Schedule. A failure that prevents outbound transmission of Dosing Data to the Dosing Systems at any Facility shall be classified as Severity 2 under the Service Level Schedule, unless it qualifies as Severity 1 under that schedule.

6.3 **Suspension.** Either Party may suspend the outbound data flow described in paragraph 2.1(a) at any Facility, by notice to the other Party's designated contact, if it reasonably believes that continued transmission presents an imminent risk to persons, property or the environment. The suspending Party shall restore the data flow as soon as the risk has been addressed. During any suspension, Licensee shall operate the affected Dosing Systems in accordance with paragraph 4.6.

6.4 **Monitoring.** Licensor shall monitor the Dosing Integration for transmission errors and repeated retry failures. Licensor shall send automated alerts to the Licensee contacts designated in the Integration Specification within fifteen (15) minutes after the Dosing Integration detects a failed transmission that it cannot resolve through its automatic retry logic.

## 7. Change Control

7.1 **Changes to the Dosing Integration.** Licensor shall make changes to the Dosing Integration, including changes required by Updates to the Software, only in accordance with the change control procedures in the Quality Agreement. Licensor shall give Licensee at least thirty (30) days' advance written notice of any change that alters a data field, format, unit of measure or validation rule described in the Integration Specification, unless the change is required to correct a Severity 1 or Severity 2 issue.

7.2 **Changes to Dosing Systems.** Licensee shall give Licensor at least thirty (30) days' advance written notice of any planned replacement of a Dosing System, change of Dosing Vendor, or upgrade of Dosing System controller software at any Facility. Any work Licensor performs to adapt the Dosing Integration to such a change shall be performed under a Statement of Work or a change order under Section 3.6.

7.3 **Updating the Integration Specification.** Licensor shall update the Integration Specification to reflect each change made under this paragraph 7 and shall deliver the updated version to Licensee within ten (10) business days after the change is deployed.

## 8. Data and Security

8.1 **Dosing Data as Licensee Data.** Dosing Data, and dosing event records received from the Dosing Systems through the Dosing Integration, are Licensee Data for all purposes of the License Agreement. This includes Sections 7 and 8.

8.2 **Security.** Licensor's security program under Section 7.3 extends to the Dosing Integration and to all components of it that Licensor hosts or controls. Licensor shall not establish any remote connection to a Dosing System other than through the architecture described in the Integration Specification.

8.3 **Retention.** Licensor shall retain dosing event records in the Software for the Term. On expiration or termination of the License Agreement, it shall make them available for export together with other Licensee Data under Section 7.8.

8.4 **Dosing Vendor Access.** Licensee may give a Dosing Vendor read-only access to the dosing reports in the VamuxRoute Analytics module. The Dosing Vendor's personnel are treated as Authorized Users for purposes of Section 2.2. Licensee shall ensure that each such Dosing Vendor is bound by confidentiality obligations at least as protective of Licensor's Confidential Information as those in Section 8.

## 9. Fees

9.1 **Integration Fees.** Licensor shall not charge any additional subscription fee for use of the Dosing Integration at the Facilities. Fees for Professional Services relating to the Dosing Integration are payable in accordance with paragraph 2.6 and Section 6.2.

9.2 **Expenses.** Section 6.3 applies to travel and lodging expenses that Licensor incurs in performing on-site testing and deployment of the Dosing Integration.

## 10. Term

10.1 **Duration.** This Side Letter takes effect on the date of this Side Letter and continues for the Term of the License Agreement. It terminates automatically on the expiration or termination of the License Agreement.

10.2 **Termination of the Dosing Integration.** Licensee may discontinue use of the Dosing Integration at any Facility, or at all Facilities, on sixty (60) days' written notice to Licensor. Discontinuance does not affect the License Agreement or Licensee's use of the Software. Licensor shall disable the outbound and inbound data flows at the affected Facilities on the effective date of discontinuance.

10.3 **Survival.** Paragraphs 1, 3, 8.1 and 8.3, and this paragraph 10.3, survive any discontinuance under paragraph 10.2 and any expiration or termination of this Side Letter, with respect to Integration Claims arising from Dosing Data supplied before the effective date of discontinuance, expiration or termination.

## 11. Representatives and Notices

11.1 **Integration Contacts.** Each Party shall designate in the Integration Specification a primary and a secondary technical contact for the Dosing Integration. Each Party may change its contacts by written notice to the other Party.

11.2 **Notices.** Notices under this Side Letter shall be given in accordance with Section 17.1. Operational notices under paragraphs 6.3 and 6.4 may also be given by telephone or email to the designated integration contacts.

## 12. General

12.1 **Relationship to the License Agreement.** This Side Letter supplements the License Agreement. Except as expressly set out in this Side Letter, the License Agreement remains unchanged and in full force and effect.

12.2 **Governing Law and Forum.** Sections 16.1 through 16.4 apply to this Side Letter as if set out in full in it.

12.3 **Amendment and Waiver.** This Side Letter may be amended or waived only in accordance with Section 17.6.

12.4 **Confidentiality.** The terms of this Side Letter are Confidential Information of each Party under Section 8.

12.5 **Counterparts.** This Side Letter may be executed in counterparts, and signatures delivered by PDF, DocuSign or other electronic means are deemed original signatures, in each case in accordance with Section 17.14.

Please confirm Licensee's agreement to the terms of this Side Letter by countersigning below and returning a copy to us.

Very truly yours,

**VAMUX SOFTWARE, INC.**

By: ______________________________
Name: Dana K. Whitcombe
Title: Chief Executive Officer

---

**ACKNOWLEDGED AND AGREED** as of the date first written above:

**RILESK LINEN SERVICES, INC.**

By: ______________________________
Name: Marcus J. Ilverson
Title: President

---

## SCHEDULE 1

### INITIAL DOSING INTEGRATION DATA FIELDS (INDICATIVE)

The following fields are indicative only. The definitive field list, formats and validation rules will be set out in the Integration Specification under paragraph 2.3.

**Part 1: Outbound (Software to Dosing Systems)**

| Field | Description | Source |
|---|---|---|
| Load ID | Unique identifier of the staged load | VamuxRoute Plant Production |
| Facility Code | Identifier of the Facility | VamuxRoute configuration |
| Machine ID | Tunnel washer module or washer-extractor identifier | VamuxRoute configuration |
| Linen Category Code | Category of linen in the load (e.g., surgical, patient gown, bath, bed, food and beverage) | Licensee Dosing Data |
| Soil Classification | Light, medium, heavy or stained/rewash | Licensee Dosing Data |
| Load Weight | Soil weight in pounds | VamuxRoute Plant Production |
| Formula ID | Wash formula assigned through the formula mapping table | Licensee Dosing Data |

**Part 2: Inbound (Dosing Systems to Software)**

| Field | Description |
|---|---|
| Load ID | Echo of outbound Load ID |
| Formula Executed | Formula ID actually run by the Dosing System |
| Chemical Volumes | Volume injected per chemical product, in fluid ounces |
| Cycle Start / End | Timestamps of cycle start and completion |
| Temperature and pH Readings | Readings recorded by the Dosing System at each bath step |
| Alarm / Fault Codes | Any alarm or fault raised during the cycle |

**Part 3: Reporting Outputs**

1. Chemical consumption per hundredweight processed, by Facility, shift and linen category.
2. Formula compliance rate (formula executed compared with formula assigned).
3. Rewash rate correlated with formula, soil classification and Dosing System alarms.
4. Dosing alarm and fault history, by machine and by Facility.