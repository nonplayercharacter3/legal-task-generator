# LANESCAN™ PRODUCT SPECIFICATION SHEET

**Peitiv Lanesystems, Inc.**
8200 Research Commons Drive, Austin, Texas 78759
Document No. PLS-LS-SPEC-300 | Revision C | Issued January 12, 2026

## 1. PURPOSE AND SCOPE

1.1 **Purpose.** This specification sheet describes the LaneScan™ vehicle diagnostic and condition-reporting system supplied by Peitiv Lanesystems, Inc. ("**Peitiv**"). It covers the hardware kits, embedded firmware, application software and hosted services that make up the system. It also states the installation, power, network, environmental and data security requirements for operating the system at a wholesale vehicle auction facility.

1.2 **Use with Other Documents.** This sheet forms part of the product documentation Peitiv makes generally available for the LaneScan system. Read it together with the LaneScan Installation Guide (Document No. PLS-LS-INST-310), the LaneScan Lane Console User Manual (Document No. PLS-LS-UM-320), the LaneScan Writer Tablet User Manual (Document No. PLS-LS-UM-321) and the LaneScan Integration Interface Guide (Document No. PLS-LS-API-330). Where a customer's agreement with Peitiv sets commercial terms, service levels, warranties or acceptance criteria, those terms are governed by that agreement and not by this sheet.

1.3 **Revision.** This Revision C replaces Revision B, dated August 4, 2025. Revision C adds the outdoor-exposed variants of the scanning head and lane camera (Section 4.4), updates the charging cradle connector rating (Section 5.3) and moves the hosted services to the 4.x platform (Section 7).

## 2. SYSTEM OVERVIEW

2.1 **Function.** The LaneScan system captures diagnostic, identification and image data from vehicles as they pass through an auction lane or are inspected in a staging or inspection area. From that data it generates draft condition reports. Condition-report writers review, edit and finalize those reports on handheld tablets or at the lane console. Finalized reports and images are published to the auction operator's auction management system and online bidding or dealer-facing platforms through standard interfaces.

2.2 **System Architecture.** The system has four layers:

(a) **Lane hardware:** overhead scanning heads and lane cameras mounted at each lane scanning position, connected by wired Ethernet to the site network;

(b) **Writer hardware:** handheld tablets and on-board diagnostic interface modules used by condition-report writers at the vehicle;

(c) **Site software:** the LaneScan Lane Console application, one instance per facility, which coordinates lane hardware, queues vehicles and displays live capture status; and

(d) **Hosted services:** the LaneScan condition-report generation software and associated cloud-hosted services, which store data, generate reports, manage users and provide the integration endpoints.

2.3 **Product Family.** LaneScan hardware is supplied as kits. Each kit is one unit for ordering, pricing and subscription purposes. Two kit configurations are available, as described in Section 3.

## 3. KIT CONFIGURATIONS

3.1 **Lane Configuration Kit (Model LS-LK).** One LS-LK kit equips one lane scanning position and contains:

| Component | Model | Quantity |
|---|---|---|
| Overhead scanning head | SH-400 (indoor) or SH-400X (outdoor-exposed) | 1 |
| Lane camera | LC-12 (indoor) or LC-12X (outdoor-exposed) | 2 |
| Mounting hardware set | MK-C (canopy) or MK-G (gantry) | 1 set |
| Power and data cabling set | CB-L25 (25 ft) or CB-L50 (50 ft) | 1 set |
| Lane signal beacon | LB-2 | 1 |
| Quick start card and calibration target | QS-LK / CT-1 | 1 each |

3.2 **Writer Configuration Kit (Model LS-WK).** One LS-WK kit equips one condition-report writing station and contains:

| Component | Model | Quantity |
|---|---|---|
| Handheld tablet | HT-10 | 1 |
| Protective case with hand strap | PC-10 | 1 |
| Charging cradle with power supply | CC-10 | 1 |
| On-board diagnostic interface module | ODI-2 | 1 |
| OBD-II connector cable (6 ft, coiled) | OC-6 | 1 |
| Tablet stylus (tethered) | ST-1 | 1 |

3.3 **Selecting Configurations.** A site survey determines the number of lane scanning positions and condition-report writing stations at a facility, and therefore the split between LS-LK and LS-WK kits. As a general guide, one LS-LK kit per active lane and one or two LS-WK kits per active lane will support typical wholesale lane throughput. Facilities with large pre-sale inspection areas may need additional LS-WK kits.

3.4 **Indoor and Outdoor-Exposed Variants.** The SH-400 and LC-12 are rated for installation under a covered canopy or in an enclosed lane building. Lanes that are open-sided, or where the equipment is exposed to direct precipitation or wind-driven rain, require the SH-400X and LC-12X variants. These variants share the same mounting interface and cabling as the indoor models and are ordered within the same LS-LK kit. The environmental ratings for each variant are stated in Section 4.4.

## 4. LANE HARDWARE SPECIFICATIONS

4.1 **Overhead Scanning Head (SH-400 / SH-400X).**

| Parameter | Specification |
|---|---|
| Function | Top-down imaging, VIN plate and windshield label read, roof and hood surface capture, vehicle presence detection |
| Imaging sensor | 20 MP global-shutter CMOS, with structured-light surface profiling module |
| Illumination | Integrated LED array, 5,700 K, flicker-free, with automatic exposure compensation |
| VIN read capability | Windshield VIN plate and barcode label; up to 1.2 m read distance |
| Vehicle presence detection | Dual time-of-flight sensors |
| Mounting height | 3.4 m to 5.2 m above lane surface |
| Lane width coverage | Up to 4.6 m at maximum mounting height |
| Network | 1 × 1000BASE-T Ethernet (RJ45, shielded) |
| Power | 100–240 V AC, 50/60 Hz; 85 W typical, 140 W peak (SH-400X heater active: 210 W peak) |
| Dimensions (L × W × H) | 610 × 340 × 190 mm |
| Weight | 11.8 kg (SH-400); 13.4 kg (SH-400X) |
| Housing | Powder-coated aluminum; polycarbonate optical window with anti-reflective coating |

4.2 **Lane Camera (LC-12 / LC-12X).**

| Parameter | Specification |
|---|---|
| Function | Side profile, front and rear quarter, wheel and tire, and undercarriage-angle image capture |
| Imaging sensor | 12 MP rolling-shutter CMOS, HDR mode |
| Lens | Motorized varifocal, 4.1–16 mm |
| Field of view | 31°–98° horizontal, adjustable at calibration |
| Glare control | Polarizing filter; optional anti-glare shroud (model AGS-12) for low-angle sunlight |
| Network | 1 × 1000BASE-T Ethernet with PoE+ (IEEE 802.3at) via lane junction box |
| Power | PoE+ from lane junction box; 18 W typical (LC-12X heater active: 25.5 W) |
| Dimensions (L × W × H) | 240 × 110 × 105 mm |
| Weight | 1.6 kg (LC-12); 1.9 kg (LC-12X) |

4.3 **Mounting Hardware.**

(a) **MK-C (canopy):** Unistrut-compatible clamp assembly for steel canopy purlins from 100 mm to 250 mm in depth, with adjustable drop rods.

(b) **MK-G (gantry):** Bolt-through bracket assembly for steel gantry beams, including vibration-damping isolators and a secondary safety lanyard.

(c) **Structural load:** The mounting points for one LS-LK kit must support a static load of at least 45 kg at the scanning head position and 10 kg at each lane camera position, with a safety factor of not less than 3. The installer must confirm that the mounting structure meets these loads during the site survey.

(d) **Cable management:** Each mounting hardware set includes cable trays, strain-relief clamps and drip loops for outdoor-exposed installations.

4.4 **Environmental Ratings.**

| Parameter | SH-400 / LC-12 (indoor) | SH-400X / LC-12X (outdoor-exposed) |
|---|---|---|
| Ingress protection | IP54 | IP66 |
| Operating temperature | 0 °C to 45 °C | −30 °C to 55 °C (integrated heater and window de-icer) |
| Storage temperature | −20 °C to 60 °C | −40 °C to 70 °C |
| Relative humidity | 10% to 90%, non-condensing | 5% to 100%, condensing |
| Vibration | IEC 60068-2-6, 2 g, 10–150 Hz | IEC 60068-2-6, 3 g, 10–150 Hz |
| Impact | IK08 | IK10 |
| UV resistance | Not rated for direct sunlight exposure | UL 746C (f1) |
| Wind load (mounted) | Not applicable | Rated to 160 km/h with MK-G mounting |

4.5 **Lane Junction Box (LJB-4).** Each lane scanning position uses one lane junction box, included in the CB-L25 or CB-L50 cabling set. It provides a four-port gigabit PoE+ switch, surge protection on all ports and a single uplink to the site network. The LJB-4 has an IP65 enclosure and accepts a single 120 V AC input.

4.6 **Lane Signal Beacon (LB-2).** The LB-2 is a three-color LED beacon. It indicates to lane personnel when the lane is ready for the next vehicle (green), when capture is in progress (amber) and when a fault requires attention (red, flashing).

## 5. WRITER HARDWARE SPECIFICATIONS

5.1 **Handheld Tablet (HT-10).**

| Parameter | Specification |
|---|---|
| Display | 10.1 in, 1920 × 1200, 1,000 nit, glove-capable touch |
| Processor / memory | Octa-core 2.4 GHz / 8 GB RAM |
| Storage | 128 GB, hardware-encrypted |
| Cameras | 13 MP rear with LED flash; 5 MP front |
| Wireless | Wi-Fi 6 (802.11ax), dual band; Bluetooth 5.2 |
| Battery | 10,000 mAh, hot-swappable; 10 hours typical use per charge |
| Ruggedization | IP65; MIL-STD-810H drop rated to 1.5 m onto plywood over concrete (with PC-10 case) |
| Operating temperature | −10 °C to 50 °C |
| Weight | 780 g (920 g with PC-10 case) |
| Device management | Enrolled in LaneScan device management; supports remote lock and remote wipe |

5.2 **On-Board Diagnostic Interface Module (ODI-2).**

| Parameter | Specification |
|---|---|
| Vehicle interface | SAE J1962 (OBD-II) connector via OC-6 cable |
| Supported protocols | SAE J1850 PWM and VPW, ISO 9141-2, ISO 14230-4 (KWP2000), ISO 15765-4 (CAN), SAE J2284 |
| Data retrieved | VIN (Mode 09), stored and pending diagnostic trouble codes, readiness monitors, freeze-frame data, odometer where supported by the vehicle, battery voltage |
| Host connection | Bluetooth 5.2 to paired HT-10 tablet |
| Power | Vehicle supplied, 9–16 V DC; internal backup cell for safe disconnect |
| Housing | IP54, high-visibility orange, with magnetic mount |
| Operating temperature | −20 °C to 60 °C |

Data retrieval depends on what the vehicle's on-board systems expose through the OBD-II port. Some vehicle makes, model years and powertrains do not report all data elements, or report them only through manufacturer-specific parameters. Peitiv publishes vehicle coverage updates with each firmware release.

5.3 **Charging Cradle (CC-10).**

| Parameter | Specification |
|---|---|
| Function | Charges one HT-10 tablet and one spare battery |
| Input | 100–240 V AC, 50/60 Hz, via included power supply |
| Charge time | 0% to 80% in 2.5 hours |
| Connector | Spring-loaded pogo-pin contacts, gold-plated |
| Connector rating | 15,000 mating cycles |
| Mounting | Desk or wall mount; optional four-bay gang mount (model CC-10G4) |

## 6. SYSTEM PERFORMANCE

6.1 **Performance Characteristics.** The following figures describe system performance under the reference conditions in Section 6.2. Actual performance depends on lane layout, lighting, vehicle mix, network conditions and operator practice.

| Metric | Typical Performance |
|---|---|
| Scan cycle time per vehicle (lane entry to completed diagnostic capture) | 45 to 75 seconds |
| VIN and odometer capture agreement with manual check | 99.5% or higher |
| Diagnostic trouble code retrieval, OBD-II compliant vehicles | 98.5% or higher |
| Complete, correctly exposed image set per vehicle | 98% or higher |
| Draft condition report generation after capture | Under 20 seconds |
| Transfer of finalized report and images to integrated systems | Under 2 minutes |
| Lane throughput, single lane | Up to 60 vehicles per hour |

6.2 **Reference Conditions.** The figures in Section 6.1 were measured at Peitiv's Austin validation lane. The measurements used a sample of 400 passenger vehicles and light trucks of model years 2012 through 2025, with lane hardware installed and calibrated in accordance with the Installation Guide, and a site network meeting Section 8.

6.3 **Image Set.** The standard LaneScan image set comprises 24 images per vehicle: front, rear, both sides, four quarter views, roof, hood, four wheel-and-tire views, odometer, VIN plate, interior front, interior rear, cargo area, engine bay and four damage-detail slots. Operators may configure up to 16 additional images per vehicle.

6.4 **Availability of Hosted Services.** Peitiv designs the hosted services for an availability target of 99.9% per calendar month, excluding scheduled maintenance. Scheduled maintenance is performed between 11:00 p.m. and 4:00 a.m. Central Time. Lane hardware can continue capturing and queuing data locally for up to 12 hours if connection to the hosted services is lost. Queued data uploads automatically when the connection is restored.

## 7. SOFTWARE

7.1 **Components.** The LaneScan software comprises:

(a) **LaneScan firmware,** embedded in each SH-400, LC-12, ODI-2 and LJB-4 device, and in the LaneScan image on each HT-10 tablet;

(b) **LaneScan Lane Console application,** installed on a Peitiv-specified console workstation at each facility (one instance per facility);

(c) **LaneScan condition-report generation software,** which generates draft reports from captured data using the operator's configured template, grading scale, damage codes and announcement categories; and

(d) **LaneScan cloud-hosted services** (platform version 4.x), which provide data storage, report generation, user management, device management, analytics and integration endpoints.

7.2 **Lane Console Workstation.** The minimum workstation specification is: Windows 11 Pro or Enterprise (64-bit); 6-core processor, 3.0 GHz or faster; 16 GB RAM; 512 GB SSD; two 24 in displays at 1920 × 1080 or higher; one gigabit Ethernet port. Peitiv can supply a pre-configured workstation (model LCW-11) on request.

7.3 **Configuration.** Through the administrator interface, operators can configure:

(a) condition-report templates and report sections;

(b) grading scales, including numeric, letter and custom scales;

(c) damage codes, severity levels and photo requirements per code;

(d) announcement categories and required disclosures;

(e) user roles, access permissions and facility assignments; and

(f) lane assignments and vehicle queue rules.

7.4 **Integration Interfaces.** The hosted services provide the following standard interfaces, documented in the Integration Interface Guide:

(a) **Report Export API:** REST/JSON interface that delivers finalized condition reports and image references to an auction management system, with webhook notification on finalization;

(b) **Publication API:** REST/JSON interface that publishes condition reports and image sets to online bidding and dealer-facing platforms, with configurable field mapping;

(c) **Consignment Import API:** REST/JSON interface and scheduled SFTP batch import for consignment records and vehicle identification data; and

(d) **Image Delivery:** time-limited signed URLs for image retrieval, with optional bulk push to operator-designated storage.

All interfaces use OAuth 2.0 client-credentials authentication and TLS 1.2 or higher.

7.5 **Updates.** Peitiv issues firmware and software maintenance releases monthly and feature releases quarterly. Each release is accompanied by release notes that describe new features, fixes, vehicle coverage changes and any change to functions used to produce condition reports. Device firmware updates are staged through LaneScan device management and installed at a time the facility schedules.

7.6 **Reporting.** The hosted services provide standard dashboards for lane throughput, scan cycle time, device availability, capture exceptions and report finalization times. These dashboards can be exported in CSV and PDF formats.

## 8. SITE REQUIREMENTS

8.1 **Power.**

(a) Each lane scanning position requires a dedicated 120 V, 20 A circuit, terminated within 3 ft (0.9 m) of the planned mounting point of the lane junction box.

(b) Each charging cradle requires a standard 120 V receptacle. Up to four CC-10 cradles may share one 15 A circuit.

(c) The lane console workstation requires a standard 120 V receptacle. Peitiv recommends an uninterruptible power supply of at least 1,000 VA for the workstation and the core site network switch.

8.2 **Network.**

(a) **Wired:** Each lane scanning position and the lane console location requires one wired Ethernet drop (Cat 6 or better) to the site network.

(b) **Wireless:** Wireless coverage across the inspection and staging areas must deliver at least −67 dBm signal strength and 20 Mbps throughput per active tablet on the 5 GHz band.

(c) **Bandwidth:** Peitiv recommends sustained upstream internet bandwidth of 10 Mbps per active lane, with a minimum of 50 Mbps per facility.

(d) **Outbound access:** The site network must permit outbound connections from LaneScan devices and the console workstation to the LaneScan hosted services as follows:

| Port / Protocol | Purpose |
|---|---|
| TCP 443 (HTTPS) | Hosted services, report and image upload, integration endpoints, device management |
| TCP 8883 (MQTT over TLS) | Device telemetry and lane status messaging |
| UDP 123 (NTP) | Time synchronization |
| UDP 53 / TCP 53 (DNS) | Name resolution, via site resolver |

No inbound ports need to be opened. Peitiv publishes the current hostnames for allow-listing in the Installation Guide.

8.3 **Lighting.** Ambient lane lighting should be at least 300 lux at the lane surface. Scanning heads compensate for variable lighting. However, direct low-angle sunlight entering open lane ends can affect lane camera exposure. In that case the site survey may recommend AGS-12 anti-glare shrouds or a different camera position.

8.4 **Physical Layout.** Each lane scanning position requires a straight lane section of at least 7 m. The vehicle must be able to come to a full stop with the front axle within ±0.5 m of the calibration mark. Writer stations should be located within 15 m of the lane exit or in the designated inspection area.

8.5 **Spares Storage.** Spare scanning heads, lane cameras, interface modules and tablets should be stored in a secure, climate-controlled room at 10 °C to 30 °C and below 70% relative humidity.

## 9. INSTALLATION AND CALIBRATION

9.1 **Installation.** Installation must be carried out by Peitiv-certified installers in accordance with the Installation Guide. A typical lane scanning position takes 6 to 8 hours to install and calibrate, with the lane closed to traffic.

9.2 **Calibration.** Each lane is calibrated using the CT-1 calibration target and a reference vehicle. Calibration sets the camera field of view, focus, exposure profile, vehicle stop position and VIN read zone. The installer records the calibration settings in the as-built record for the facility.

9.3 **Recalibration.** Lane hardware should be recalibrated:

(a) at each quarterly preventive maintenance visit;

(b) after any replacement of a scanning head or lane camera;

(c) after any change to lane geometry, mounting structure or lane lighting; and

(d) whenever the hosted services report a sustained increase in capture exceptions for a lane.

9.4 **Preventive Maintenance.** The recommended quarterly preventive maintenance comprises: cleaning of optical windows and camera lenses; recalibration under Section 9.3; firmware version verification; inspection of mounting hardware, safety lanyards and cabling; testing of ODI-2 modules and OC-6 cables; and inspection of CC-10 charging contacts.

## 10. DATA SECURITY

10.1 **Encryption.** LaneScan encrypts data in transit using TLS 1.2 or higher, and at rest using AES-256. This includes data stored on HT-10 tablets, on lane hardware local queues and in the hosted services.

10.2 **Device Security.** Each LaneScan device has a unique hardware identity and a signed firmware image with secure boot. Devices authenticate to the hosted services with device certificates issued by Peitiv's private certificate authority. Device certificates can be revoked through device management.

10.3 **Access Control.** The hosted services use role-based access control, unique user IDs and multi-factor authentication for administrator roles. They support single sign-on through SAML 2.0 and OpenID Connect.

10.4 **Logging.** The hosted services log user access, configuration changes, report edits and finalization events. Logs are retained for at least 12 months.

10.5 **Hosting Location.** The hosted services, including storage and backups, are hosted in data centers located in the United States.

10.6 **Device Retirement.** Before any LaneScan device leaves a facility for repair or disposal, its local storage is cryptographically wiped through device management. If remote wipe cannot be confirmed, the device is transported under Peitiv's chain-of-custody procedure. Storage media are sanitized in accordance with NIST Special Publication 800-88.

10.7 **Assurance.** Peitiv obtains an annual SOC 2 Type II report covering the hosted services and commissions an annual independent penetration test of the hosted services and the Lane Console application.

## 11. COMPLIANCE AND CERTIFICATIONS

11.1 **Electrical Safety.** SH-400, SH-400X, LC-12, LC-12X, LJB-4, CC-10 and the CC-10 power supply are listed to UL 62368-1 / CSA C22.2 No. 62368-1.

11.2 **Radio Frequency.** HT-10 and ODI-2 comply with FCC Part 15 (Class B) and ISED Canada ICES-003 and RSS-247. Lane hardware complies with FCC Part 15 (Class A).

11.3 **Environmental.** All LaneScan hardware is RoHS 3 compliant (EU Directive 2015/863) and complies with California Proposition 65 labeling requirements.

11.4 **Export Classification.** LaneScan hardware and software are classified under ECCN 5A992.c and 5D992.c, respectively.

11.5 **Batteries.** HT-10 batteries comply with UN 38.3 and are shipped in accordance with applicable hazardous materials transportation rules.

## 12. ORDERING INFORMATION

12.1 **Part Numbers.**

| Part Number | Description |
|---|---|
| LS-LK-IC | Lane configuration kit, indoor, canopy mount |
| LS-LK-IG | Lane configuration kit, indoor, gantry mount |
| LS-LK-XC | Lane configuration kit, outdoor-exposed, canopy mount |
| LS-LK-XG | Lane configuration kit, outdoor-exposed, gantry mount |
| LS-WK | Writer configuration kit |
| AGS-12 | Anti-glare shroud for LC-12 / LC-12X (accessory) |
| CC-10G4 | Four-bay gang mount for CC-10 (accessory) |
| LCW-11 | Pre-configured Lane Console workstation (optional) |

12.2 **Standard Lead Times.** Standard lead time for LS-LK and LS-WK kits is six (6) to eight (8) weeks after receipt of a signed order, for quantities of up to 100 kits per shipment. Larger quantities are scheduled in consecutive shipments. Standard lead time for accessories and individual replacement components is two (2) weeks. Peitiv confirms the delivery schedule for each order in writing.

12.3 **Software Subscription.** Each kit requires a LaneScan software subscription. This subscription covers the firmware, the Lane Console application for the facility, the condition-report generation software and the hosted services. Pricing and subscription terms are stated in the customer's order documents.

12.4 **Warranty and Support.** Hardware warranty, software warranty and support services are provided in accordance with the customer's agreement with Peitiv.

## 13. CONTACT

13.1 For technical questions about this specification sheet, contact:

Peitiv Lanesystems, Inc. – Product Engineering
8200 Research Commons Drive, Austin, Texas 78759
Email: productsupport@peitivlane.com

13.2 For ordering, contact your Peitiv account director.

13.3 Updates to this specification sheet are issued as new revisions under the same document number. Each revision is made in accordance with the terms of the applicable customer agreement.

*LaneScan is a trademark of Peitiv Lanesystems, Inc. All other trademarks are the property of their respective owners.*