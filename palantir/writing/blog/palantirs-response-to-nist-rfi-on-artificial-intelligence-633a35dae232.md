---
title: "Palantir’s Response to NIST RFI on Artificial Intelligence"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/palantirs-response-to-nist-rfi-on-artificial-intelligence-633a35dae232"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2024-02-20"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "abad8a5a7214d6a38f519eb55a6ddfecae7c4c43104e0bc70a5f60720ad5555c"
raw_url: "https://web.archive.org/web/20260929202620id_/https://blog.palantir.com/palantirs-response-to-nist-rfi-on-artificial-intelligence-633a35dae232"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Palantir’s Response to NIST RFI on Artificial Intelligence

Author: Palantir
Published: Feb 20, 2024

![](https://miro.medium.com/v2/resize:fit:1400/1*KhBGgTs55X5SJNwlUK-_LA.png)

## Introduction

As part of the process laid out in the Biden-Harris Administration’s [Executive Order on Safe, Secure, and Trustworthy AI](https://www.whitehouse.gov/briefing-room/statements-releases/2023/10/30/fact-sheet-president-biden-issues-executive-order-on-safe-secure-and-trustworthy-artificial-intelligence/), the National Institute of Standards and Technology (NIST) released a [request for information](https://www.federalregister.gov/documents/2023/12/21/2023-28232/request-for-information-rfi-related-to-nists-assignments-under-sections-41-45-and-11-of-the) to assist the agency in carrying out its obligations under the Executive Order. Palantir is proud to continue our [ongoing contributions](https://www.palantir.com/pcl/palantir-ai-policy-contributions/) to these AI policy discussions and [share our recommendations](https://www.regulations.gov/comment/NIST-2023-0009-0129) on how NIST can advance the safe, secure, and trustworthy use of AI.

## Summary of Response to NIST

In our [response to NIST](https://www.regulations.gov/comment/NIST-2023-0009-0129), we highlighted four areas of focus aligned to two of the themes in the RFI: “Developing Guidelines, Standards, and Best Practices for AI Safety and Security,” as well as “Advance Responsible Global Technical Standards for AI Development.” Our response draws from both a [body of prior contributions to AI policy](https://www.palantir.com/pcl/palantir-ai-policy-contributions/), as well as our first-hand experience building foundational software for AI/ML. We encourage interested readers and policymakers to explore our full response, but here we provide a brief summary of the key themes addressed therein.

### Foundational Investments in Digital Infrastructure for AI

Based on our 20-plus years of experience, we have observed the importance of grounding AI systems — for both traditional machine learning (ML) applications and for Generative AI, including Large Language Models (LLMs) — with foundational investments in a broader digital infrastructure. As such, we encouraged NIST to incorporate guidance for such digital infrastructures as part of their best practices for safe, secure, and trustworthy AI. We specifically highlighted requirements for building effective and responsible digital infrastructures for AI systems in areas of access controls, data protection, data governance, multi-stakeholder collaboration, and iterative development for decision support. This recommendation to NIST builds specifically upon [our prior recommendations](https://blog.palantir.com/palantirs-response-to-omb-on-ai-governance-innovation-and-risk-management-1e2be610a6e9) to the Office of Management and Budget as it works to carry out its own obligations under the Executive Order.

### Red-teaming and Beyond: T&E strategies for assessing Generative AI use cases

Our response emphasized that a robust testing and evaluation (T&E) process is essential for ensuring that AI systems and models are safe for deployment and operate as intended. From Palantir’s experience building [industry-leading capabilities](https://blog.palantir.com/enabling-responsible-ai-in-palantir-foundry-ac23e3ad7500) for AI T&E, we recommended that NIST consider a broad spectrum of T&E processes and approaches. While red-teaming has garnered much attention in recent AI policy discourse, it is not the only available methodology, nor is it always the most appropriate or effective way to evaluate and address Generative AI risks. For red-teaming to be most impactful, we advocate that it should be considered in conjunction with a broader risk management framework that may include methods and strategies drawn from a diverse range of T&E techniques that each have their own context-specific strengths and weaknesses. We highlighted four types of T&E strategies — Basic-level T&E Strategies, Advanced-level T&E Strategies, Operational Testing Strategies, and Scenario and Simulation Testing Strategies — that NIST should consider when drafting guidance on T&E of AI systems and especially, Generative AI and LLMs.

### Privacy-Enhancing Technologies for AI

We commended the Executive Order’s emphasis on using privacy-enhancing technologies to protect privacy and civil liberties. It is for this same reason that Palantir [established](https://blog.palantir.com/privacy-civil-liberties-engineering-palantir-explained-5-4f027b207923) one of the world’s first [Privacy & Civil Liberties Engineering teams](https://www.palantir.com/pcl/team/) more than 10 years ago, specifically to focus on the development and deployment of [privacy-protective technologies](https://www.palantir.com/pcl/technologies/). Based on our experience building technology to uphold privacy and civil liberties, we advised NIST to adopt a broad definition of privacy-enhancing technologies (PETs) in order to encompass core data protection functions such as data minimization, purpose/use limitation, storage limitation, and management of sensitive data, all of which are highly effective at protecting privacy in practical applications of AI. We have long-held that data protection technologies, as part of a basic category of first-order PETs, can be [more effective](https://blog.palantir.com/privacy-enhancing-technologies-pets-an-adoption-guide-palantir-rfx-blog-series-6-b02dad56e9da) in practice than their more exotic, less proven counterparts. We highlighted several of our own privacy-protective capabilities to demonstrate the effectiveness of these tools in practice, including [systems for granular data deletion](https://www.palantir.com/pcl/data-protection/deletion/) and [purpose-based access controls](https://blog.palantir.com/purpose-based-access-controls-at-palantir-f419faa400b3).

### How to Create Beneficial and Responsible Global Technical Standards

Lastly, we discussed the need for balancing both country- and domain-specific regulatory standards, as well as global technical standards that can address shared opportunities and risks that transcend national borders. We emphasized the importance of the U.S. — through NIST, the U.S. Artificial Intelligence Safety Institute, and other efforts — acting as a first-mover to lay the groundwork for global technical standards. We believe that the U.S. is well-positioned to take a leadership role in coordinating across international AI regulatory efforts, and can help overcome the challenges of multiple competing — and potentially incompatible — standards. In addition, we included specific methodological suggestions for developing such a global standard, including coordinating on the use of common definitions and technical references, as well as encouraging NIST to create avenues for dialogue with the commercial sector, academia, and civil society.

## Conclusion

Our response to NIST builds on our prior responses on critical matters of technology policy to the [FTC](https://blog.palantir.com/palantirs-response-to-the-ftc-on-commercial-surveillance-and-data-security-rulemaking-33271bb83e6d), [NTIA](https://blog.palantir.com/palantirs-response-to-ntia-on-ai-accountability-policy-428ebb33698d), [OSTP](https://blog.palantir.com/palantirs-response-to-the-ostp-national-priorities-for-artificial-intelligence-rfi-205686ec41c0), and [OMB](https://blog.palantir.com/palantirs-response-to-omb-on-ai-governance-innovation-and-risk-management-1e2be610a6e9). We encourage readers interested in learning more about Palantir’s position and perspective in these AI governance discussions to explore our [comprehensive collection of AI policy contributions](https://www.palantir.com/pcl/palantir-ai-policy-contributions/).

* * *

## Authors

Anthony Bak, Head of AI Implementation, Palantir Technologies
Courtney Bowman, Global Director of Privacy and Civil Liberties Engineering, Palantir Technologies
Arnav Jagasia, Privacy and Civil Liberties Engineering Lead, Palantir Technologies
Carmen Jenkins, Solutions Lead, Commerce, Palantir Technologies
Morgan Kaplan, Senior Policy & Communications Lead, Palantir Technologies
