---
title: "Data Lifecycles: Protecting Data with Privacy First Principles"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/protecting-data-with-privacy-first-principles-f76f20d8e63"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2023-06-16"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "ffd380509d6d9bdd35af0778deab38ba3b1b698666fb9bb23cb96625c1726a63"
raw_url: "https://web.archive.org/web/20261118163209id_/https://blog.palantir.com/protecting-data-with-privacy-first-principles-f76f20d8e63"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Data Lifecycles: Protecting Data with Privacy First Principles

Author: Palantir
Published: Jun 16, 2023

![](https://miro.medium.com/v2/resize:fit:1400/1*Ba_yX_HKUjrAcsf1rxHJeQ.png)

From the [Ukraine war](https://www.palantir.com/newsroom/letters/letter-from-the-ceo/software-and-war/) and [COVID-19 pandemic](https://www.youtube.com/watch?v=1aIz4CJzR8Y) to preventing wildfires in [California](https://www.youtube.com/watch?v=dwwhy_N8vSE) and facilitating [cancer research](https://www.youtube.com/watch?v=GfbEbQNqDAc) — Palantir’s [impact](https://www.palantir.com/impact/) in supporting mission critical problems is widely known. What may be less apparent is the effort it takes for our products to even be in the room when it comes to enabling solutions for these real-world challenges.

Most institutions we work with require us to meet and exceed specific requirements before they are willing to trust our platforms with their most sensitive data — this is something we have invested 20 years of engineering into and continuously adapt based on learnings in the field.

We have seen organizations approach data protection assessments of our product from a variety of levels — some work towards the lower bound of data protection and privacy regulations and laws, others have built their brand on security and privacy.

In this post, we will cover how we use privacy first principles to approach data protection broadly and in Palantir Foundry *throughout* the data lifecycle — from the moment it lands in the platform, right through to when that data should be deleted.

## A brief history

While there are many privacy frameworks, we’ll use the [Fair Information Practice Principles (FIPPs)](https://www.fpc.gov/resources/fipps/) as one of the most widely accepted privacy frameworks. These were first proposed in the 1973 report “Records, Computers and the Rights of Citizens” by the Secretary’s Advisory Committee on Automated Personal Data Systems, U.S. Department of Health, Education, and Welfare — with a [long history of evolution and adaptions since](https://bobgellman.com/rg-docs/rg-FIPShistory.pdf), and push for core principles including:

- Accountability and Auditing (A&A)
- Individual Participation (IP)
- Data Minimization (DM)
- Purpose Specification (PS)
- Use Limitation (UL)
- Data Quality and Integrity (DQ&I)
- Security (S)
- Transparency (T)

What may be surprising is that these privacy concepts existed well before mobile phones, the internet, GPS, and social media — the root of much of the privacy community’s consternation in the last few decades. Yet, in each new iteration of data protection regulations — whether it’s [HIPAA](https://www.hhs.gov/hipaa/index.html), [GDPR](https://gdpr.eu/tag/gdpr/), [LGPD](https://iapp.org/media/pdf/resource_center/Brazilian_General_Data_Protection_Law.pdf), [CCPA/CPRA](https://oag.ca.gov/privacy/ccpa), or others — the FIPPs tend to lend a consistent set of principles across these ever-changing assemblage of acronyms.

## How we approach it?

We are often asked how our products comply with different data protection regulations. More specifically:

- **Aligning with Privacy Principles** — We require our products to implement technical controls that map to privacy principles, such as FIPPs, *before* they can be used by our customers. This is further detailed in ***How it works in Palantir Foundry*** below.
- **Tackling the Most Stringent Privacy and Security Requirements** — Our products have been deployed in sensitive environments with some of the most stringent data protection requirements, which has pushed us to innovate and develop advanced privacy and security functionalities. These capabilities are then fed back into the core product, which benefit all our customer deployments.
- **Building for Configurability** — We know that compliance doesn’t always come out of the box — privacy is context-dependent and this means solutions need to be context-aware. Instead of designing for specific checklists by sector or country, we’ve designed our products to be highly configurable so organizations can adapt the platform to their specific needs.

Our approach has enabled us to quickly ensure our clients not only meet the base privacy requirements relevant to them, but also achieve more ambitious privacy objectives.

## What do we mean by data lifecycles?

Data lifecycles normally start from collection and ends with deletion. Since Palantir’s products do not collect data and instead support our customers in the processing of their data, we’ll approach this topic starting from the data ingestion phase. Below we outline some distinct phases in the data lifecycle that prompt data protection needs:

![](https://miro.medium.com/v2/resize:fit:1400/1*NHElt-0aSJOgrFDX_hq1nA.jpeg)

- **Ingestion** — Data makes its debut in Foundry at the data ingestion phase. This is when data should be hosted in an appropriate environment, sensitivity classified, access controlled, cataloged, and tagged.
- **Preparation and Integration** — Data is then transformed and integrated with other datasets to be operationalized via analytics, models, or applications to support users of all different types. Here, we ensure data is prepared to the right level of granularity, appropriately permissioned, and checked for data quality.
- **Interaction and Analysis** — Once the data is prepared, it is then time for users to interact with it. This means not only ensuring the data is access controlled, but also that data is only used for appropriate purposes.
- **Deletion** — Eventually, data and related artifacts will no longer be needed and should be deleted to reduce risk.

## How it works in Palantir Foundry

Organizations often have steps prior to the data actually landing onto the platform.

**Cataloging Data Governance Requirements [S, A&A, UL, DM]**

Many organizations require identifying data protection and governance requirements prior to the data being used and do so with [data catalogs](https://blog.palantir.com/data-cataloging-bringing-order-to-chaos-9fa0db75f3f0). Capturing this information within the platform allows the data governance instructions to sit alongside the data, streamlining the process for getting context and using the data.

Once data has been approved, it’s time to bring the data onto the platform.

- **Implementing User Prompts and Checks [A&A]** — When users bring sensitive data onto the platform such as through [data connections](https://www.palantir.com/docs/foundry/data-connection/overview/) or [drag-and-drop](https://www.palantir.com/docs/foundry/data-connection/overview/) capabilities, [Checkpoints](https://www.palantir.com/docs/foundry/checkpoints/overview/) provide a governance tool that surfaces a configurable prompt to or requests a justification from users prior to taking potentially sensitive actions in the platform.

![](https://miro.medium.com/v2/resize:fit:800/1*OQecfczFTwjdBocm4CH8wg.png)

**Setting Access Controls [S, UL]**

Organizations typically protect sensitive data by restricting user access, sometimes creating a sandbox for review before sharing data more broadly. Using [granular access controls](https://www.palantir.com/docs/foundry/security/projects-and-roles/), [markings](https://www.palantir.com/docs/foundry/security/protecting-sensitive-data/), and [restricted views](https://www.palantir.com/docs/foundry/security/restricted-views/), administrators control which users and groups can access what data and with what roles.

![](https://miro.medium.com/v2/resize:fit:800/1*9At5acJ4IZTyhEYJrdBh-g.png)

**Tagging Data** **[S, UL, DM]**

As described in [Metadata Management for Data Protection](https://blog.palantir.com/metadata-management-for-data-protection-202852a8b33c), whether capturing PII, country-specific tags, or data protection metadata, Foundry enables users to tag data upfront which propagate everywhere the data goes across the platform. This gives users visibility into characteristics and metadata about the sensitive data.

![](https://miro.medium.com/v2/resize:fit:1400/1*yx0Jde6EWYjsPBj1u1zmaw.jpeg)

Next, users can add some monitoring on where that sensitive data flows throughout the platform.

**Detecting PII and Sensitive Data [S, UL]**

Upon landing in the platform, Foundry Inference can be configured to allow administrators to set organization-specific definitions of sensitive data to alert, triage, and track sensitive data. For instance, when PII is detected, the platform can immediately lock down or alert reviewers to check the dataset to ensure it is only in authorized spaces and accessible by appropriate users.

![](https://miro.medium.com/v2/resize:fit:1400/1*28eQFEk0cGnU-_dp-jI5aA.png)

## Preparation and Integration

After data is ingested, tagged, and properly landed onto the platform, the next step is to ensure the necessary data minimization strategies, data quality checks, and access controls are applied everywhere the data goes.

**De-identifying and Aggregating Data [DM, UL]**

A common method of minimizing data and enforcing “need-to-know” access, while still allowing users to leverage the utility of data, is to prepare and transform the data to different levels of granularity. Some [strategies](https://blog.palantir.com/beyond-anonymisation-palantir-explained-3-46d9924df953):

- **Dropping PII** **—** Transforming data with Foundry applications to remove, filter, or replace sensitive data like PII in datasets using code or point-and-click front-ends.
- **Aggregation —** Converting line-level individual data into aggregated data that reduce the ability to identify or re-identify an individual.
- **Generalization** — Suppressing or reducing the granularity of information (e.g., bucketing age ranges) allowing data to retain line-level granularity, but with less specificity that could be used to re-identify an individual. This can be achieved using Foundry data transformation applications, such as the [*k-anonymization Contour board*](https://www.palantir.com/docs/foundry/contour/boards-descriptions/#transform-data).
- **Obfuscation** — Masking, hashing, scrambling, or encrypting data in place of the original identifying data can reduce its re-identifiability. For instance, [Foundry Cipher](https://www.palantir.com/docs/foundry/cipher/overview/) applies cryptographic operations to obfuscate sensitive data values by default, while enabling authorized users to request decryption of those values after providing justification.

![](https://miro.medium.com/v2/resize:fit:1400/1*Kps2wpSAWoE7H6tdpS-2Fw.gif)

**Monitoring Data Quality** **[DQ&I]**

As we describe in our earlier post [Trust in Data (Palantir Explained, #4)](https://blog.palantir.com/trust-in-data-palantir-explained-4-c2adcdc31325), Foundry allows users to leverage tools to make sure data is accurate, timely, and complete when representing individuals.

**Validating Permissions** **[S]**

As artifacts and resources are built, integrated, and joined together, it is important to continually monitor and check appropriate permissions and that they adhere to relevant policies. The [Data Lineage](https://www.palantir.com/docs/foundry/data-lineage/overview/) tool gives all users, including data protection leads and platform administrators, the ability to inspect who has access to what data throughout the platform.

![](https://miro.medium.com/v2/resize:fit:1400/1*6WPVZplRJmajZrT6EdZ1Bg.png)

### Interaction and Analysis

As data is handled by users, it is important to ensure accountable use of that data throughout the platform.

**Capturing Purposes of Sensitive Data Use or Actions (e.g., Export and Downloads) [PS, A&A, UL]**

For sensitive data, ensuring users are only using data for approved purposes becomes vital. This can be done with [Checkpoints](https://www.palantir.com/docs/foundry/security/checkpoints/) and with [Purpose-based Access Controls at Palantir (Palantir Explained, #2)](https://blog.palantir.com/purpose-based-access-controls-at-palantir-f419faa400b3), where all access to data can be traced to why the user needs it and matched to the authorized purposes. Another common configuration is setting up justifications or acknowledgements prior to data being exported from the platform, where these interactions are logged and audited directly on the platform.

![](https://miro.medium.com/v2/resize:fit:1400/1*2zFMAyD-7X5dppdG6ux66w.png)

**Auditing User Interactions** **[A&A]**

Foundry captures audit logs, which has information such as *who* performed *what* action *when* and *where*, to enable monitoring the appropriate use of sensitive data. Organizations should [monitor security audit logs](https://www.palantir.com/docs/foundry/security/monitor-audit-logs/) to identify anomalous behavior as well as understand any unauthorized access patterns as described in [Building Software for a Zero Trust World](https://blog.palantir.com/building-software-for-a-zero-trust-world-61d440e5976e).

![](https://miro.medium.com/v2/resize:fit:1400/1*0zk-I2R4nn5iOFssd0oBHQ.png)

**Tracking Uses for Data Subject Rights [IP, T]**

From models to applications to reports, all artifacts are registered and can be visualized through Foundry’s [Data Lineage](https://www.palantir.com/docs/foundry/data-lineage/overview/) capability, meaning organizations can trace how data from any data subject is used for varying purposes on the platform. This makes workflows such as creating Data Subject Requests to help data subjects understand how their data is used by an organization possible.

### Deletion

When data finally reaches its end of life, whether through the data no longer being useful or due to governance policies, it is eventually time for deletion.

**Deleting Data [DM]**

Foundry provides administrators tools to set retention dates and delete data to adhere to legal hold or regulatory requirements, as well as for Right to be Forgotten requests. Leveraging Palantir’s data lineage tracking, Foundry allow administrators to [trace data use across the platform and perform necessary deletions](https://www.palantir.com/assets/xrfr7uokpv1b/7ruwRAh1hvQiOCFdHGrjPt/5f9f71bc63229939d3d7bd051a316ca7/PCL-data-deletion_whitepaper_2022.pdf).

**Decommissioning Projects [DM]**

Whether for a migration or a decommissioning of entire use cases, Foundry has deletion protocols that deletes all resources through each layer of Foundry starting with access controls, then the application, storage, backup, and cloud infrastructure layers.

## Conclusion

It can be overwhelming to think about the best way to ensure compliance and establish necessary policies when handling sensitive data, but Foundry provides the technical frameworks and tools to support best practices within the platform to complement organizational policies. Whether supporting health data for critical hospital operations to personnel data for the Department of Defense or marketing data for European customers, Palantir has worked with some of the most sensitive and protected data, while further supporting differentiated capabilities requiring best in class security and privacy, such as [secure collaboration for defense](https://www.palantir.com/offerings/defense/secure-collaboration/capabilities/) to [data sharing for health research](https://www.palantir.com/newsroom/press-releases/nih-continues-collaboration-with-palantir-technologies/).

While many organizations aim for compliance, we also know that regulations will often lag against the pace of technology, so we have invested in building privacy protective technologies from the first principles of privacy. Over time, we have seen how this has paid off in not only future-proofing our technology and architecture, but also continuing to push the boundaries of what is possible with our clients.

* * *

### Author

Alice Yu, Privacy & Civil Liberties Commercial and Public Health Lead, Palantir Technologies
