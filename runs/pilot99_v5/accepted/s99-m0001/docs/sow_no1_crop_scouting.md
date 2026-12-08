# STATEMENT OF WORK NO. 1

## Crop Scouting, Multispectral Imaging and Variable-Rate Prescription Mapping: Iowa and Nebraska Row-Crop Program

This Statement of Work No. 1 (this "**SOW**") is entered into as of March 1, 2025 (the "**SOW Effective Date**") by and between:

**Prepov Grain & Agronomy, Inc.**, an Iowa corporation with its principal place of business at 2140 Prairie Ridge Parkway, Ames, Iowa 50010 ("**Customer**"); and

**Bramis Aerial Analytics, LLC**, a Delaware limited liability company with its principal place of business at 915 Haymarket Square, Suite 400, Lincoln, Nebraska 68508 ("**Provider**").

This SOW is a Statement of Work under the Master Services Agreement between Customer and Provider dated as of March 1, 2025 (the "**MSA**"). It is governed by the MSA and incorporates its terms. The Service Level Schedule dated as of March 1, 2025 (the "**Schedule**") applies to the Services under this SOW.

## 1. DEFINITIONS AND INTERPRETATION

**1.1 MSA Definitions.** Capitalized terms used but not defined in this SOW have the meanings given in the MSA or, if not defined there, in the Schedule.

**1.2 Additional Definitions.** In this SOW:

"**Covered Fields**" means the fields within the Program Regions that Customer designates for the Services under Section 2.3, as changed from time to time under Section 2.5 of the MSA or a change order under Section 2.4 of the MSA.

"**Field Register**" means the register of Covered Fields maintained on the Platform under Section 2.4.

"**Growing Season**" means, for each calendar year during the SOW Term, the period from April 1 through September 30 of that year.

"**Program Regions**" means the regions described in Section 2.2.

"**Scouting Window**" means, for each Scouting Cycle, the scheduling window for that Scouting Cycle set out in Section 3.2. Each Scouting Window is the Flight Completion Window for the relevant Scouting Cycle for the purposes of the Schedule.

"**SOW Term**" has the meaning given in Section 7.1.

**1.3 Interpretation.** Section 1.2 of the MSA applies to this SOW. References to Sections are to sections of this SOW unless otherwise stated.

## 2. SCOPE AND COVERED ACREAGE

**2.1 Covered Acreage.** The Services under this SOW cover 42,000 acres in Iowa and Nebraska, consisting of corn and soybean fields managed or advised by Customer or its Affiliates on behalf of Growers.

**2.2 Program Regions.** The covered acreage is allocated among the following Program Regions:

| Program Region | Counties | Approximate Acreage |
|---|---|---|
| Central Iowa | Story, Boone, Hamilton, Marshall and Polk Counties, Iowa | 16,000 acres |
| Northwest Iowa | Sioux, O'Brien, Plymouth and Cherokee Counties, Iowa | 11,500 acres |
| Eastern Nebraska | Platte, Colfax, Butler and Saunders Counties, Nebraska | 14,500 acres |
| **Total** | | **42,000 acres** |

The acreage in each Program Region is approximate. Customer may reallocate acreage among Program Regions under Section 2.5 of the MSA, provided that the total covered acreage stays within the limits in that Section.

**2.3 Designation of Covered Fields.** No later than March 15 of each year during the SOW Term, Customer shall give Provider, through the Platform or in a shapefile or GeoJSON file, the field boundaries, Grower name, field identifier, crop type, planting date (when known) and access instructions for each Covered Field for the coming Growing Season. For the 2025 Growing Season, Customer shall give that information no later than March 25, 2025. Customer may update the information under Section 5.1 of the MSA and add or remove fields under Section 2.5 of the MSA.

**2.4 Field Register.** Provider shall maintain on the Platform a Field Register that lists, for each Covered Field, the information supplied under Section 2.3, the Program Region, the calculated acreage, and the Scouting Cycles for which the field is designated. Acreage for invoicing purposes is the acreage within the field boundary supplied by Customer, as shown in the Field Register and rounded to the nearest one-tenth (0.1) acre. Provider shall notify Customer within five (5) Business Days after receiving field boundary data if it identifies any overlap, gap or apparent error in that data.

**2.5 Crop Types.** The Services under this SOW are for corn (field and seed) and soybeans. Customer may ask Provider to include fields of other row crops within the Program Regions. Provider shall not unreasonably refuse, and the Fees in Section 4.1 apply to those fields unless the Parties agree otherwise in a change order.

## 3. SERVICES

**3.1 Description of Services.** For each Covered Field and each Scouting Cycle for which that field is designated, Provider shall:

(a) plan and perform a scouting flight with complete sensor coverage of the field, using multispectral sensors capturing at least the blue, green, red, red-edge and near-infrared bands, and, where Section 3.4 requires, a radiometric thermal sensor;

(b) process the captured data into the processed field imagery described in Section 3.3;

(c) deliver the processed field imagery and the related Deliverables to the Platform in accordance with the Imagery Delivery SLA;

(d) identify and flag in each field report any areas of apparent stand loss, nutrient stress, water stress, weed escape, disease pressure, hail or wind damage, ponding or other anomalies, with georeferenced polygons and an estimated affected area; and

(e) prepare variable-rate prescription maps and files on receipt of Prescription Requests, in accordance with Section 3.5.

**3.2 Scouting Cycles and Scouting Windows.** Provider shall perform up to six (6) Scouting Cycles in each Growing Season, within the following Scouting Windows:

| Scouting Cycle | Purpose | Scouting Window |
|---|---|---|
| Cycle 1 | Pre-plant and early emergence: residue, drainage and soil variability | April 1 – April 30 |
| Cycle 2 | Emergence and stand assessment | May 15 – June 5 |
| Cycle 3 | Early vegetative growth; in-season nitrogen assessment | June 10 – June 30 |
| Cycle 4 | Late vegetative growth; pre-tassel nitrogen and fungicide assessment | July 1 – July 20 |
| Cycle 5 | Reproductive stage; disease, water stress and pest pressure | July 25 – August 15 |
| Cycle 6 | Late season; yield estimation and harvest planning | August 20 – September 15 |

Customer shall designate, in the information given under Section 2.3, which Covered Fields are to be flown in each Scouting Cycle. Unless Customer designates otherwise, each Covered Field is designated for Cycles 2 through 6. Customer may change those designations for a Scouting Cycle under Section 2.5 of the MSA. Each Scouting Window may be extended only in accordance with Section 4.2 of the Schedule or by change order.

**3.3 Imagery Specifications.** Processed field imagery under this SOW shall comprise, for each Covered Field flown:

(a) a georeferenced orthomosaic in true color;

(b) NDVI and NDRE index layers, together with any other vegetation index that Customer reasonably requests in the information given under Section 2.3, from among those that Provider's platform supports;

(c) for fields and Scouting Cycles designated under Section 3.4, a calibrated thermal layer;

(d) a field report in PDF format summarizing the anomalies identified under Section 3.1(d); and

(e) the underlying anomaly polygons in shapefile and GeoJSON formats.

For the purposes of Section 2.4(a) of the Schedule, the required ground sample distance is no coarser than four (4) centimeters per pixel for multispectral layers and twelve (12) centimeters per pixel for thermal layers.

**3.4 Thermal Imaging.** Provider shall capture a thermal layer for all irrigated Covered Fields in the Eastern Nebraska Program Region during Cycles 4 and 5, and for any other Covered Field and Scouting Cycle that Customer designates at least ten (10) Business Days before the start of the relevant Scouting Window. Thermal capture is included in the Fees under Section 4.1.

**3.5 Prescription Mapping.** On receipt of a Prescription Request, Provider shall prepare a variable-rate prescription map and file for each identified Covered Field in accordance with the following agronomic parameters, as varied for a particular field by the Prescription Request:

(a) **In-season nitrogen (corn):** management zones derived from the most recent NDRE layer and Customer-supplied soil data, with at least three (3) and no more than seven (7) zones per field, a minimum zone size of one (1) acre, and rates within the minimum and maximum pounds per acre that Customer specifies in the Prescription Request;

(b) **Variable-rate seeding (corn and soybeans):** zones derived from multi-year imagery, yield maps and soil data that Customer supplies, with seeding rates within the ranges that Customer specifies;

(c) **Fungicide and foliar application:** treat/no-treat or variable-rate zones derived from the most recent multispectral layer and any anomaly polygons identified under Section 3.1(d); and

(d) **Phosphorus, potassium and lime:** zones derived from Customer-supplied soil test data and imagery, at rates that Customer specifies.

Each prescription file shall be supplied in one or more of the following formats, as stated in the Prescription Request: ISO 11783 (ISOXML) task data; shapefile with rate attribute; John Deere Operations Center-compatible format; and Climate FieldView-compatible format. Each prescription file shall include a summary of the total product required and the area covered. Prescription mapping is included in the Fees under Section 4.1 for up to two (2) Prescription Requests per Covered Field per Growing Season. Further Prescription Requests are charged under Section 4.2.

**3.6 Platform Access.** Provider shall give Customer access to the Platform under Section 10.5 of the MSA for up to seventy-five (75) named users designated by Customer, at no additional charge. Customer may designate Grower users, with access limited to the Deliverables for that Grower's own fields. Provider shall configure role-based permissions as Customer reasonably directs.

**3.7 Grower Notifications.** At Customer's request, Provider shall send automated email or text notifications to a Grower when imagery for that Grower's fields is delivered, using templates approved by Customer. Notifications shall identify Customer as the source of the Services and shall not promote any Provider product or service.

**3.8 End-of-Season Deliverables.** No later than November 15 of each year during the SOW Term, Provider shall deliver to Customer:

(a) an archive of all processed field imagery and prescription files delivered during that Growing Season, organized by Program Region, Grower and field, in commonly used, machine-readable formats;

(b) a season summary report for each Program Region, setting out the acreage flown in each Scouting Cycle, the principal anomalies identified, and the prescription maps delivered; and

(c) any multi-season comparison layers that Customer reasonably requests for fields flown in more than one Growing Season.

**3.9 Exclusions.** The following are outside the scope of this SOW unless added by change order: (a) ground-truth soil or tissue sampling; (b) spraying or application of any crop input by aircraft; (c) livestock, pasture or specialty crop scouting; and (d) operations outside the Program Regions.

## 4. FEES AND PAYMENT

**4.1 Fees.** Customer shall pay Provider $14.75 per acre per scouting cycle. The Fee for each Scouting Cycle is calculated by multiplying that rate by the acreage of the Covered Fields flown in that Scouting Cycle, as shown in the Field Register. A Covered Field is flown in a Scouting Cycle when it has been flown with complete sensor coverage and the processed field imagery for it has been delivered. Fields designated for a Scouting Cycle but removed under Section 2.5 of the MSA before the start of the relevant Scouting Window are not charged.

**4.2 Additional Services.** The following additional services are charged at the following rates, if Customer requests them in writing:

| Additional Service | Rate |
|---|---|
| Prescription Requests beyond the allowance in Section 3.5 | $85.00 per field per prescription |
| Unscheduled flights requested by Customer outside a Scouting Window (for example, after a hail or wind event) | $16.50 per acre, with a minimum charge of $750 per request |
| Custom analysis or reporting not described in Section 3 | $165.00 per hour |
| Transition assistance under Section 18.7 of the MSA | $145.00 per hour for analysts; $195.00 per hour for project managers |

Re-flights and corrections that Provider performs under Section 13.3 of the MSA or Section 8.2 of the Schedule are not additional services and are not charged.

**4.3 Inclusions.** The Fees in Sections 4.1 and 4.2 cover all labor, aircraft, sensors, vehicles, travel, lodging, processing, data storage and Platform costs. There are no reimbursable expenses under this SOW, except as Customer approves in writing in advance under Section 7.7 of the MSA.

**4.4 Invoicing.** Provider shall invoice Customer monthly in arrears under Section 7.2 of the MSA. Each invoice shall list, for each Program Region and Scouting Cycle, the Covered Fields flown during the invoiced month and their acreage, together with any additional services under Section 4.2, any service credits applied under the Schedule, and the SOW number. Invoices shall be sent by email to accountspayable@prepovgrain.com, with a copy to the Customer project contact named in Section 6.1.

**4.5 Payment.** Customer shall pay each undisputed invoice in accordance with Sections 7.3 and 7.4 of the MSA.

**4.6 Fixed Pricing.** The Fees in Sections 4.1 and 4.2 are fixed for the SOW Term under Section 7.6 of the MSA.

**4.7 No Minimum Commitment.** Customer is not obliged to designate any minimum acreage for any Scouting Cycle. Customer's obligation to pay Fees is limited to the Fees for Services actually performed in accordance with this SOW.

## 5. FLIGHT OPERATIONS AND FIELD ACCESS

**5.1 Operating Base.** Provider shall operate the Services from its Lincoln, Nebraska operations center and from field crews based in or near the Program Regions during each Growing Season. No later than the date of the operations plan under Section 5.4 of the Schedule, Provider shall tell Customer the number of crews, remote pilots and aircraft it will allocate to each Program Region.

**5.2 Flight Planning.** Provider shall post a rolling seven (7) day flight schedule on the Platform during each Scouting Window, showing the Covered Fields planned for each day. Provider shall update the schedule by 6:00 p.m. Central Time on the preceding day. Customer may ask Provider to prioritize particular Covered Fields within a Scouting Window, and Provider shall use commercially reasonable efforts to accommodate those requests.

**5.3 Field Access.** Provider shall comply with Section 4.4 of the MSA and with any access instructions in the Field Register. Unless the Field Register states otherwise, Provider shall: (a) launch and recover aircraft from field edges, field roads or Grower-approved areas only; (b) not drive vehicles into standing crops; (c) close all gates it opens; and (d) observe any biosecurity instructions for livestock operations adjacent to Covered Fields.

**5.4 Grower Contact.** Provider shall not contact a Grower directly about the Services, other than for day-of-flight access coordination or through notifications under Section 3.7, without the prior approval of the Customer project contact.

**5.5 Regulatory Matters.** Provider shall perform all Flight Operations under this SOW in compliance with Section 4.2 of the MSA. Provider shall promptly notify Customer of any Covered Field that lies within controlled airspace or near a heliport, airstrip or other aviation facility, and of any authorization that Provider must obtain before flying it.

**5.6 Incidents.** Provider shall report all incidents under Section 4.3 of the MSA to the Customer project contact by telephone and email within the time stated in that Section.

## 6. PROJECT CONTACTS AND KEY PERSONNEL

**6.1 Customer Project Contact.** Customer's project contact for this SOW is:

Thomas J. Reinke
Director of Precision Agronomy
Prepov Grain & Agronomy, Inc.
Email: treinke@prepovgrain.com
Telephone: (515) 555-0148

The Customer project contact is authorized to give day-to-day instructions and approvals under this SOW, including Prescription Requests, field designations and access instructions, as provided in Section 5.3 of the MSA. Customer may name additional regional contacts for each Program Region by notice to Provider's project contact. A regional contact may submit Prescription Requests for fields in that region.

**6.2 Provider Project Contact.** Provider's project contact for this SOW is:

Alicia M. Vance
Account Operations Manager
Bramis Aerial Analytics, LLC
Email: avance@bramisaerial.com
Telephone: (402) 555-0172

**6.3 Key Personnel.** The following individuals are key Personnel for the purposes of Section 9.2 of the MSA:

| Name | Role |
|---|---|
| Alicia M. Vance | Account Operations Manager and Provider project contact |
| Rafael C. Dunmore | Chief Remote Pilot, Flight Operations |
| Dr. Priya N. Castellano | Lead Agronomic Data Scientist, prescription mapping |

**6.4 Communications.** Operational communications under this SOW may be exchanged by email or through the Platform between the project contacts, as provided in the last paragraph of Section 21.1 of the MSA. Monthly Service Reports for this SOW shall be delivered to the Customer project contact and to any regional contacts named under Section 6.1, in accordance with Section 5.1 of the Schedule.

**6.5 Weekly Calls.** During each Scouting Window, the project contacts or their delegates shall hold a weekly call to review flight progress, delivery status, anomalies of agronomic significance and upcoming Prescription Requests.

## 7. TERM

**7.1 SOW Term.** This SOW begins on the SOW Effective Date and continues until the expiry of the Initial Term of the MSA (the "**SOW Term**"), unless terminated earlier in accordance with the MSA or the Schedule. The SOW Term includes the 2025, 2026 and 2027 Growing Seasons.

**7.2 Later Seasons.** Any Services for a Growing Season after the SOW Term require a new SOW or a written amendment to this SOW in accordance with Section 21.6 of the MSA.

**7.3 Termination.** This SOW may be terminated in accordance with Section 18 of the MSA and Section 6 of the Schedule. On expiry or termination, Sections 18.6 and 18.7 of the MSA apply, and Provider shall make the end-of-season deliveries under Section 3.8 for the Growing Season then in progress, covering Services performed up to the effective date of termination.

## 8. SERVICE LEVELS

**8.1 Schedule Applies.** All Service Levels, service credits and remedies in the Schedule apply to this SOW without variation.

**8.2 Measurement.** Service Levels under this SOW are measured across all Program Regions together for each Measurement Month. Provider shall also break down performance against the Imagery Delivery SLA and the Flight Completion SLA by Program Region in each Monthly Service Report.

**8.3 Off-Season Months.** Measurement Months in which no Qualifying Flights occur under this SOW are treated as provided in Section 6.1 of the Schedule.

## 9. CUSTOMER DATA

**9.1 Customer Data.** All field boundaries, imagery, index layers, anomaly polygons, prescription files, reports and Grower information collected, generated or delivered under this SOW are Customer Data. They are subject to Section 11 of the MSA and the DPA.

**9.2 Storage Location.** Provider shall store Customer Data collected under this SOW only in data centers located in the United States.

**9.3 Retention During SOW Term.** During the SOW Term, Provider shall keep all processed field imagery and prescription files for every Growing Season accessible on the Platform, so that Customer can compare fields across seasons.

## 10. ACCEPTANCE

**10.1 Review.** Customer may review each Deliverable on delivery. If a Deliverable does not conform to this SOW or the Accuracy Standard, Customer shall notify Provider through the Platform or by email to Provider's project contact, identifying the non-conformity in reasonable detail.

**10.2 Correction.** Provider shall correct and redeliver a non-conforming Deliverable, or re-fly the affected field, in accordance with Section 8.2 of the Schedule and Section 13.3 of the MSA.

**10.3 No Deemed Waiver.** Customer's use of a Deliverable, or its payment of an invoice that includes the Fees for it, does not waive Customer's rights for any non-conformity in that Deliverable.

## 11. GENERAL

**11.1 Incorporation.** The MSA, the Schedule and the DPA apply to this SOW. Section 1.3 of the MSA applies to any conflict or inconsistency among them and this SOW.

**11.2 Changes.** Changes to this SOW may be made only by change order under Section 2.4 of the MSA or by written amendment under Section 21.6 of the MSA.

**11.3 Notices.** Formal notices under this SOW must be given in accordance with Section 21.1 of the MSA.

**11.4 Counterparts.** This SOW may be executed in counterparts and by electronic signature in accordance with Section 21.12 of the MSA.

*[Signature page follows.]*

---

IN WITNESS WHEREOF, the Parties have caused this Statement of Work No. 1 to be executed by their duly authorized representatives as of the SOW Effective Date.

**PREPOV GRAIN & AGRONOMY, INC.**

By: ______________________________
Name: Margaret L. Hollister
Title: Chief Executive Officer
Date: March 1, 2025

**BRAMIS AERIAL ANALYTICS, LLC**

By: ______________________________
Name: Daniel R. Okafor
Title: President
Date: March 1, 2025