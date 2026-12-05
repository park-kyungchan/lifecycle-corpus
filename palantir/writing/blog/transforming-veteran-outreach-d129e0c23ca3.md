---
title: "Transforming Veteran Outreach"
subtitle: "VA & Palantir Improve Care Enrollment for Veterans Exposed to Toxic Burn Pits"
author: "Palantir"
source_url: "https://blog.palantir.com/transforming-veteran-outreach-d129e0c23ca3"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2024-05-31"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "899eea39d2c0ff92b8fd3860c00940de3178075bd136aba2af27104c64bbd9a4"
raw_url: "https://web.archive.org/web/20261118163209id_/https://blog.palantir.com/transforming-veteran-outreach-d129e0c23ca3"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Transforming Veteran Outreach

*VA & Palantir Improve Care Enrollment for Veterans Exposed to Toxic Burn Pits*

Author: Palantir
Published: May 31, 2024

![](https://miro.medium.com/v2/resize:fit:1400/1*vfA0CM9wS-CUh4LT51BqIg.png)

Toxic burn pit exposures prompted the passage of the PACT Act in August 2022. Named in honor of Sergeant First Class Heath Robinson, the Promise to Address Comprehensive Toxics (PACT) Act ensures disability benefits and access to VA healthcare for millions of Veterans exposed to toxins during the wars in Vietnam, the Gulf, Afghanistan, and Iraq, and other post-9/11 combat zones. Veterans can find more information about the PACT Act and how it affects their healthcare and benefits at [VA.gov/pact](http://va.gov/pact).

The PACT Act represents the most substantial expansion of Veteran healthcare eligibility and benefits in recent years, and its implementation required the US Department of Veterans Affairs to overcome significant logistical hurdles. To provide care and benefits to the newly-eligible population, VA had to streamline historically isolated data systems, notify all eligible Veterans of their earned care while safeguarding data privacy, and promote improved communication and coordination across VA offices.

VA partnered with Palantir to build a platform to address these challenges by:

1. Integrating previously siloed personnel information to deploy a digital representation of the real-world registration outreach process, all in a secure way
2. Enabling outreach coordinators to build customized messaging to targeted cohorts of individuals
3. Implementing centralized organization of requests for outreach messaging
4. Providing visibility into the success of each outreach campaign for tracking and continuous improvement

This has enabled the VA to reach hundreds of thousands of Veterans with tailored messaging about the PACT Act. It has made a difference — after a recent messaging campaign, for example, [1,800 Vietnam Veterans](https://federalnewsnetwork.com/federal-insights/2024/04/cx-exchange-2024-vas-john-boerstler-on-expanding-outreach-to-veterans/), eligible under the PACT Act, registered for VA healthcare for the first time.

## Integrating Previously Siloed Veteran Information

The platform provides tools to identify Veterans to contact, centralize the approval process for planned communications, and automate campaign development and success tracking. This method can increase cost efficiency by targeting messaging to only those Veterans who can act upon it. By enabling more precise communication with intended populations, the VA achieves greater enrollment compared to the general unenrolled population. Ultimately, the VA is saving resources while focusing on the most crucial aspect: enhancing the healthcare of our nation’s Veterans.

In order to operationalize a solution to reach and enroll eligible Veterans, millions of data points from across VA had to be unified. By consolidating this extensive data, the process of obtaining a comprehensive view of unaffiliated, unenrolled, or non-beneficiary PACT Act-eligible Veterans was significantly simplified. The platform integrates service records, demographics, benefits, contact, and other relevant information to portray an accurate depiction of the eligible Veteran population. The utilization status surfaced crucial characteristics of Veterans’ healthcare enrollment status and eligible benefits, helping identify unenrolled Veterans. This allowed VA to develop targeted approaches that have become a cornerstone for Veteran outreach — purposefully reaching the right unenrolled Veterans for the correct reason. As a result, the platform recently supported the VA in sending [hundreds of thousands](https://federalnewsnetwork.com/federal-insights/2024/04/cx-exchange-2024-vas-john-boerstler-on-expanding-outreach-to-veterans/) of tailored emails to Afghanistan and Iraq War Veterans, informing them of their specific benefits.

## Ensuring the Security of Veteran Information

In coordination with VA’s technical leadership, Palantir implemented security measures in the platform. This collaborative approach resulted in robust and secure access requirements to ensure only necessary information was shared with users through the automated development and distribution of outreach campaign materials. This enabled necessary coordination across teams while ensuring protection of Veteran’s data privacy.

As depicted in the diagram below, all data sources integrated into the platform are stored within a secure layer, accessible only to those authorized to view PII (Personally Identifiable Information) and PHI (Protected Health Information). This data is subsequently consolidated into a unified repository for all PACT Act outreach efforts.

The platform further refines this data into operational aggregations, facilitating key field decision-making processes while preserving data privacy. Once decisions are finalized, instructions are relayed back to the PII/PHI layer to initiate direct outreach. Afterward, the data is compiled once more to offer success metrics feedback to field teams on their outreach efficacy.

![](https://miro.medium.com/v2/resize:fit:1400/1*14dPPmqjmjT8vkY8SBox0g.jpeg)

## Operationalizing Modules

### Enabling Targeted Campaigns

Leveraging a robust data foundation, the platform enables VA staff at both local and national levels to efficiently reach these Veterans and track the impact of their outreach efforts in a fully automated manner. This process provides insight into Veterans who enroll in Veterans Health Administration (VHA) healthcare or submit claims through Veterans Benefits Administration (VBA), improving the coordination between local and national offices. Previously, there was limited visibility into communication efforts, often causing overlap and unintended burden for recipients. This approach minimizes duplicate messages and ensures targeted communication for each Veteran’s unique situation.

The platform equips Public Affairs Officers in the field at hundreds of VHA facilities with key insights about PACT Act-eligible Veterans in their area. It pinpoints hotspots for future outreach and empowers Public Affairs Officers to request direct communication, streamlining the process.

### Streamlining Direct Outreach

The platform enables decentralized local outreach while providing centralized controls and governance for improved coordination across VA offices. This feature streamlines the approval process for each individual outreach request, promoting efficient PACT Act-related direct outreach efforts to Veterans. Local VA staff can request bespoke direct outreach, such as informing unaffiliated Veterans about enrollment events at local venues, which are then sent to relevant approvers and coordinators for review. Once approved, only specific users gain access to essential information required for outreach. After message delivery, local VA staff can analyze the effectiveness of their communication efforts by tracking, for instance, the number of Veterans contacted who actually enrolled in VHA healthcare.

### Results Tracking and Continuous Improvement

The platform’s built-in functionalities for monitoring and measuring the success of each outreach campaign have provided valuable insights for ongoing and future campaign development. By tracking VHA enrollment and new claims submitted to VBA, VA can now reduce Veteran communication exhaustion and leverage data-driven analytics to assess performance.

The platform provides Public Affairs Officers with a comprehensive view of all outreach coordinated through their facility, including events, direct outreach, and resulting enrollments and claims. Alongside outreach campaigns accessible to VA teams involved in direct communication with Veterans, this module has been a game-changer in gaining insights from these campaigns, allowing for constant improvement in their approach.

## What’s Next?

With this platform in hand, VA has elevated its outreach capabilities, fostering even greater positive impact on Veterans moving forward. The transformation from transactional Veteran communication to impactful Veteran outreach has been made possible with this support. As the system enables VA engagement with PACT Act-eligible Veterans, it underscores the vital need for streamlined data integration, coordinated actions for optimal results, and reliable evaluation of essential success metrics. The PACT Act ensures that Veterans and their survivors have access to the healthcare and benefits they deserve. VA can now be confident that these Veterans are made aware of the benefits they rightfully earned.

### Author

Dan Matthews, Deployment Strategist, Palantir
