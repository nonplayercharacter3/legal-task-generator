# Febeix Medical Imaging and Lousisk Analytics Announce Collaboration to Bring AI Image Reconstruction to Febeix CT and MRI Scanners

**Multi-year agreement will integrate Lousisk's ClarityRecon deep-learning reconstruction engines with Febeix scanner platforms and connect Febeix systems to Lousisk's hosted Cloud Reconstruction Service**

**FOR IMMEDIATE RELEASE**

**WAUKESHA, Wis. and BOSTON, Mass. — March 4, 2026** — Febeix Medical Imaging, Inc. ("Febeix"), a designer and manufacturer of computed tomography (CT) and magnetic resonance imaging (MRI) systems, and Lousisk Analytics Corp. ("Lousisk"), a developer of artificial-intelligence software for medical image reconstruction, today announced a multi-year collaboration. Under the collaboration, Febeix will license Lousisk's deep-learning image reconstruction software for integration with Febeix CT and MRI scanner products. Febeix will also connect its systems to Lousisk's hosted Cloud Reconstruction Service.

The companies signed a Software License Agreement on March 2, 2026. Integration work on Febeix's current CT and MRI scanner consoles and advanced workstation began this week. Febeix and Lousisk expect to deploy the Cloud Reconstruction Service first at a small group of U.S. healthcare provider pilot sites, then make it more widely available to Febeix customers, in each case subject to applicable regulatory requirements.

Financial terms of the agreement were not disclosed.

---

## 1. Overview of the Collaboration

1.1 **On-device reconstruction.** Lousisk will integrate its ClarityRecon CT Engine and ClarityRecon MR Engine with Febeix scanner consoles and workstations through the Lousisk Inference Runtime and the Lousisk Integration SDK. The integrated software is designed to reconstruct images directly on Febeix systems, so that clinicians can work with deep-learning reconstructed images inside their existing scanner workflow.

1.2 **Cloud reconstruction.** Febeix scanners will also be able to send raw or partially processed scan data to Lousisk's Cloud Reconstruction Service and receive reconstructed images in return. The Cloud Reconstruction Service runs on Lousisk-operated infrastructure in U.S. data centers. Febeix's integration includes automatic fallback to on-device reconstruction if the cloud connection is unavailable, so that examinations can continue without interruption.

1.3 **Hosted services and updates.** Febeix and its authorized users will have access to Lousisk's web-based image archive portal. Febeix will also receive Lousisk model updates and software releases through a dedicated delivery channel. Each update will go through Febeix's own verification, validation and regulatory review before it is deployed in Febeix products.

1.4 **Platforms in scope.** The initial integration program covers the following Febeix platforms:

- Febeix Aurex 128 CT
- Febeix Aurex 256 Spectral CT
- Febeix Meridian 1.5T MRI
- Febeix Meridian 3.0T MRI
- Febeix Vantis Advanced Workstation

1.5 **Shared quality framework.** The companies have entered into a Quality Agreement under which each company manages its quality-system responsibilities for the integrated software. These include design controls, change control, complaint handling and post-market surveillance. Febeix remains the legal manufacturer of its scanner products. Lousisk remains responsible for the design controls of its software.

## 2. Executive Comments

2.1 "Our customers tell us the same thing in every market we serve. They want to scan faster, reduce dose where it is clinically appropriate, and give radiologists sharper images without adding steps to the workflow," said Margaret L. Hensley, President and Chief Executive Officer of Febeix Medical Imaging. "Lousisk has built a reconstruction platform with real engineering depth. It also works both on the scanner and in the cloud, which fits how our hospital and imaging-center customers actually operate. We look forward to bringing these capabilities to Febeix users once our validation and regulatory work is complete."

2.2 "Febeix designs scanners with an engineering discipline we deeply respect, and its installed base reaches the clinicians we built ClarityRecon to serve," said Daniel R. Okafor, Chief Executive Officer of Lousisk Analytics. "Deep-learning reconstruction delivers the most value when it sits inside the imaging chain rather than bolted on at the end. Working with Febeix's engineering and clinical teams on Aurex and Meridian lets us do that properly, from raw data to the final DICOM series."

2.3 "Medical imaging is a strategic priority for our group, and this collaboration is a significant step for Lousisk's work with scanner manufacturers," said Charlotte E. Whitfield, a Director of Lousisk Group Holdings Ltd., the parent company of Lousisk Analytics. "We are committed to supporting Lousisk as it scales its products and services for Febeix and its customers."

## 3. The Technology

3.1 **ClarityRecon CT Engine.** The ClarityRecon CT Engine is a deep-learning reconstruction engine that operates on CT raw projection data. It uses trained neural network models to reconstruct images that are designed to reduce noise and preserve fine anatomical detail compared with conventional reconstruction techniques. The engine supports the reconstruction kernels listed in its product documentation. It is designed to run on scanner console hardware through the Lousisk Inference Runtime.

3.2 **ClarityRecon MR Engine.** The ClarityRecon MR Engine reconstructs images from undersampled MRI k-space data. Undersampled acquisitions can shorten scan times. The MR Engine is designed to recover image quality from those acquisitions for the sequences listed in its product documentation, including the brain and musculoskeletal protocols that the companies will evaluate first.

3.3 **Lousisk Inference Runtime.** The Inference Runtime is Lousisk's on-device execution environment for its reconstruction models. It is designed to make efficient use of the GPU and CPU resources available on scanner consoles and workstations and to deliver consistent reconstruction times across supported hardware configurations.

3.4 **Lousisk Integration SDK.** The Integration SDK provides the application programming interfaces, libraries, sample code and integration guides that Febeix engineers will use to embed ClarityRecon in Febeix console software and to connect Febeix systems to the Cloud Reconstruction Service.

3.5 **Model governance.** Each Lousisk reconstruction model is versioned and documented. Lousisk maintains records of the training, tuning and test data characteristics for each model version and validates every release against independent test data sets before it is made available to manufacturers. Under the companies' agreements, Febeix will receive advance notice and validation data for any update that changes a reconstruction model or its intended use. Febeix will decide independently whether and when to deploy each update in its products.

## 4. Integration Program

4.1 **Project structure.** The integration program is led by a joint team of Febeix and Lousisk engineers, clinical applications specialists and quality personnel, and is overseen by a steering committee that includes executive sponsors from both companies. The program runs in defined phases:

- technical discovery of Febeix console software architecture, raw data formats and DICOM output pipelines;
- design of the integration for each Febeix platform, including interface control and cybersecurity architecture;
- on-device integration and integration testing;
- configuration of cloud connectivity, test environments and fallback behavior;
- site onboarding and validation of the Cloud Reconstruction Service at pilot sites; and
- training of Febeix field service engineers, clinical applications specialists and support teams.

4.2 **Pilot sites.** The companies will deploy the Cloud Reconstruction Service first at three U.S. healthcare provider sites that use Febeix CT and MRI systems. During a validation phase, connected scanners will send reconstruction requests to the Cloud Reconstruction Service in parallel with on-device reconstruction. The companies will compare latency, reliability, image quality and DICOM conformance before any pilot site uses cloud-reconstructed images in production clinical use. Images reconstructed during the validation phase will not be used for diagnosis unless a pilot site elects otherwise.

4.3 **Clinical evaluation.** Image quality evaluation will include phantom testing and blinded review of paired studies by board-certified radiologists designated by Febeix. The companies intend to share findings with the clinical community through peer-reviewed publication and scientific meetings where appropriate.

4.4 **Training and support.** Febeix will provide first-line support to its customers. Lousisk will provide second- and third-tier technical support to Febeix through around-the-clock channels for critical issues. Lousisk will train Febeix field and support staff so that customers have a single, familiar point of contact for their Febeix systems.

## 5. The Cloud Reconstruction Service

5.1 **How it works.** The Cloud Reconstruction Service lets a connected Febeix scanner transmit raw or partially processed scan data over an encrypted connection to Lousisk-operated infrastructure. There, the data is reconstructed by ClarityRecon models, and the reconstructed series is returned to the scanner or routed to the site's picture archiving and communication system (PACS).

5.2 **Why cloud reconstruction.** Cloud reconstruction can extend advanced reconstruction to installed systems whose on-board compute is limited. It also lets sites use newer model versions once those versions have been validated and released for their scanners. Febeix sees cloud and on-device reconstruction as complementary options. Customers will be able to choose the configuration that suits their infrastructure, IT policies and clinical needs.

5.3 **U.S. hosting.** The Cloud Reconstruction Service and Lousisk's hosted services are operated from U.S. data centers, with a primary facility in Ashburn, Virginia, and a secondary facility in Hillsboro, Oregon, for disaster recovery and backup.

5.4 **Resilience.** Lousisk maintains a business continuity and disaster recovery program for its hosted services, including geographically separate backup facilities and annual testing. Febeix's integration is designed so that scanners revert automatically to on-device reconstruction if the Cloud Reconstruction Service cannot be reached.

## 6. Data Privacy and Security

6.1 **Protecting patient data.** Patient data processed through the Cloud Reconstruction Service and Lousisk's hosted services is subject to business associate terms that comply with the Health Insurance Portability and Accountability Act (HIPAA). Lousisk processes and stores protected health information only in the United States.

6.2 **Safeguards.** Lousisk maintains SOC 2 Type II certification for the infrastructure used to provide its hosted services. It also maintains administrative, physical and technical safeguards, including encryption of data in transit and at rest, multi-factor authentication for administrative access, continuous security monitoring and regular independent penetration testing.

6.3 **Customer data ownership.** Febeix and its healthcare provider customers own the scan data and images processed through Lousisk's services. Lousisk uses that data only to provide the services. Customer data is not used to train or improve Lousisk's models without Febeix's prior written consent.

6.4 **Data minimization.** Raw scan data and reconstructed images sent to the Cloud Reconstruction Service are retained only for as long as needed to complete and return the reconstruction, unless a customer chooses to archive images to the image archive portal.

6.5 **Medical device cybersecurity.** Lousisk will provide Febeix with the cybersecurity documentation needed for Febeix's regulatory submissions, including a software bill of materials, threat modeling and security testing results, and will maintain a coordinated vulnerability disclosure program.

## 7. Regulatory Status

7.1 **Not yet available for clinical use.** Febeix scanner products incorporating Lousisk ClarityRecon software, and the connection of Febeix products to the Lousisk Cloud Reconstruction Service, are not currently cleared or approved by the U.S. Food and Drug Administration or any other regulatory authority. They are not available for sale. Availability in any market will depend on the applicable regulatory clearances or approvals.

7.2 **Responsibilities.** Febeix, as legal manufacturer of its scanner products, will be responsible for regulatory submissions for Febeix products that incorporate Lousisk software. Lousisk will provide design history, verification and validation data, algorithm change protocols and other documentation to support those submissions.

7.3 **Clinical judgment.** ClarityRecon is a tool to assist qualified clinicians and is not a substitute for professional medical judgment.

## 8. Availability and Next Steps

8.1 **Timing.** Integration work began on signing. The companies will provide updates as the program progresses, including when pilot site deployments enter production use and as regulatory milestones are achieved.

8.2 **Customer inquiries.** Healthcare providers interested in learning more about Febeix systems with ClarityRecon reconstruction, or in taking part in future evaluations, should contact their Febeix sales representative.

8.3 **Industry events.** Febeix and Lousisk plan to give technical briefings on the integration program at upcoming radiology and medical imaging industry meetings. Details will be announced closer to those events.

## 9. About Febeix Medical Imaging, Inc.

9.1 Febeix Medical Imaging, Inc. designs, manufactures and sells CT and MRI scanners, scanner consoles, advanced visualization workstations and related software for hospitals, imaging centers and other healthcare providers. Febeix's product portfolio includes the Aurex family of CT systems, the Meridian family of MRI systems and the Vantis Advanced Workstation. Febeix is headquartered at 2250 Corporate Ridge Parkway, Waukesha, Wisconsin. Its engineering, manufacturing, service and support teams serve customers across North America and internationally.

9.2 Febeix's mission is to give clinicians clear, reliable images and to give patients an efficient and comfortable scanning experience. The company invests continuously in image quality, dose management, scan efficiency and workflow tools across its CT and MRI platforms.

## 10. About Lousisk Analytics Corp.

10.1 Lousisk Analytics Corp. develops and licenses artificial-intelligence software for the reconstruction and enhancement of medical images and operates hosted services through which that software is made available to scanner manufacturers and healthcare providers. Its ClarityRecon family of deep-learning reconstruction engines supports CT and MRI and can be deployed on scanner hardware or through Lousisk's Cloud Reconstruction Service.

10.2 Lousisk operates a quality management system certified to ISO 13485:2016 and develops its software under IEC 62304 software life-cycle processes and ISO 14971 risk management. Lousisk is headquartered at 410 Harborview Drive, Boston, Massachusetts. It is an indirect wholly owned subsidiary of Lousisk Group Holdings Ltd., which is headquartered in London, United Kingdom.

## 11. Forward-Looking Statements

11.1 This press release contains forward-looking statements, including statements about:

- the expected scope, timing and results of the integration program;
- the expected deployment of the Lousisk Cloud Reconstruction Service at pilot sites and more broadly;
- the expected clinical, operational and workflow benefits of deep-learning image reconstruction;
- anticipated regulatory submissions, clearances and approvals; and
- the future availability of Febeix products incorporating Lousisk software.

Words such as "expect," "intend," "plan," "anticipate," "believe," "will," "designed to," "may" and similar expressions identify forward-looking statements.

11.2 Forward-looking statements are based on the current expectations of Febeix and Lousisk and are subject to risks and uncertainties that could cause actual results to differ materially. These include:

- technical challenges or delays in integration, validation or deployment;
- the outcome of clinical evaluations;
- the timing and outcome of regulatory reviews;
- changes in laws and regulations, including those relating to medical devices, artificial intelligence, data privacy and cybersecurity;
- the availability and performance of third-party infrastructure and telecommunications networks;
- cybersecurity threats;
- market acceptance of AI-based reconstruction technologies; and
- general economic and industry conditions.

11.3 Forward-looking statements speak only as of the date of this press release. Neither Febeix nor Lousisk undertakes any obligation to update or revise any forward-looking statement, except as required by law.

## 12. Media Contacts

12.1 **Febeix Medical Imaging, Inc.**
Corporate Communications
2250 Corporate Ridge Parkway, Waukesha, Wisconsin 53186
Email: media@febeix.com
Telephone: +1 (262) 555-0130

12.2 **Lousisk Analytics Corp.**
Communications and Public Affairs
410 Harborview Drive, Suite 1200, Boston, Massachusetts 02210
Email: press@lousisk.com
Telephone: +1 (617) 555-0190

12.3 **Investor and analyst inquiries.** Investor and industry analyst inquiries should be directed to the media contacts above, who will route them to the appropriate team.

## 13. Trademarks and Images

13.1 Febeix, Aurex, Meridian and Vantis are trademarks of Febeix Medical Imaging, Inc. ClarityRecon and Lousisk are trademarks of Lousisk Analytics Corp. All other trademarks are the property of their respective owners. Use of Lousisk trademarks in connection with Febeix products is in accordance with Lousisk's trademark guidelines.

13.2 High-resolution product photographs, company logos and executive headshots are available to accredited media on request from the contacts in Section 12. Sample images shown in connection with this announcement are for illustration only. They were produced from phantom or de-identified research data and do not represent the performance of any cleared product.

13.3 This press release has been approved for release by both Febeix Medical Imaging, Inc. and Lousisk Analytics Corp.

\# \# \#