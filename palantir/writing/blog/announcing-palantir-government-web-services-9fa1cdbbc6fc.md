---
title: "Technical Annex: Announcing Palantir Government Web Services"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/announcing-palantir-government-web-services-9fa1cdbbc6fc"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2023-09-08"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "2aa7c6a56a1c792df35ac9721e56ff503fd13720eeabf30e616a5f56a8b0f8be"
raw_url: "https://web.archive.org/web/20260926183343id_/https://blog.palantir.com/announcing-palantir-government-web-services-9fa1cdbbc6fc"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Technical Annex: Announcing Palantir Government Web Services

Author: Palantir
Published: Sep 8, 2023

![](https://miro.medium.com/v2/resize:fit:1400/1*kWNgDFU6v3eYYNNkHCL9YQ.jpeg)

*Editor’s note: The Technical Annex is the second blog of a two part series. Read the first, From Last Supper to First Breakfast,* [*here*](https://blog.palantir.com/from-last-supper-to-first-breakfast-cb971128b0bf)*.*

Palantir Government Web Services (PGWS) aims to make the building blocks we developed over 20 years to break into and scale our government business available as discrete and individual offerings. Much like how hyperscalers enabled internet companies to build more quickly and less expensively, PGWS will enable government tech innovators to go faster and farther by leveraging accredited, compliant, and proven technology that powers Palantir’s platforms. We want to enable our customers and partners to focus their attention on the next generation of development and innovation our nation needs by leveraging the infrastructure we had to build to break into government. Our first three PGWS offerings are FedStart, Apollo, and Ontology SDKs.

## FedStart & Apollo: Eliminating the Accreditation Barriers

DevSecOps is a huge improvement over where the Department was in 2003. But it doesn’t go far enough. We built [Apollo](https://www.youtube.com/watch?v=od8-hB-OBJQ) as a DevSecOps-compliant platform to enable our engineers to continuously deliver and autonomously deploy modern software across many heterogeneous environments and networks. Most commercial companies need only run a few large, geographic instances of their software in the cloud. Solutions for the Department require deployment of 10s to 100s of microservices continuously across many air-gapped environments — across edge and cloud nodes, networks, and assets.

Current solutions don’t scale to this challenge. [Apollo’s autonomous DevSecOps](https://www.palantir.com/docs/apollo/core/introduction/index.html) approach separates services from environments to scale instances without scaling DevOps. [Lockheed](https://www.prnewswire.com/news-releases/palantir-announces-collaboration-with-lockheed-martin-focused-on-accelerating-aegis-and-future-integrated-combat-system-software-delivery-powered-by-palantir-apollo-301689406.html) is using Apollo to modernize Aegis. Anduril is evaluating Apollo on Longbow. [Cisco](https://www.youtube.com/watch?v=od8-hB-OBJQ) is using it to standardize how to deliver software across commercial and government environments. Apollo makes deploying and managing your software-as-a-service to government customers actually possible at any sort of scale without having to linearly scale high-side site reliability engineers or DevOps headcount.

Apollo integrates with your existing software development infrastructure and artifact stores to make the process of deploying your software on SC2S, C2S, air-gapped edge nodes, vehicles, and sensors easy. It automates and handles the full lifecycle, including moving binaries to networks, orchestrating deployments, roll backs, security, and vulnerability management.

In addition to Apollo, we also offer [FedStart](https://blog.palantir.com/introducing-palantir-fedstart-cd5995d0dfaa) — an accredited platform-as-a-service (PaaS) offering. Working with the department necessitates every ecosystem partner to receive accreditation for each instance of their software. Convincing sponsors to provide accreditation can take time and effort, and once partners are on board, they then have to prepare to spend 18 months and $2M on average to complete the process — an unviable option for most sensible VC-backed companies. With FedStart, companies that bring containerized offerings to our PaaS can quickly offer IL5 SaaS, and in Jan 2024, also IL6 SaaS to their customers. FedStart turns the 18 month, roughly $2M accreditation process into something that can be done in as little as 6 weeks, and at a fraction of the cost.

## Ontology Software Development Kit (SDK): Eliminating the Data Access Barrier

The second place we can provide the defense tech ecosystem an “unfair advantage” is with access to government data they’re ***authorized*** to obtain via our [Ontology Software Development Kit (OSDK)](https://www.palantir.com/docs/foundry/ontology-sdk/overview/index.html). One of the most challenging obstacles we’ve faced over the last 20 years has been the hard yards required to connect to each source system across the Department. Lacking a centralized procedure, the promise of a unified program to solve this challenge was always just around the corner but never actually materialized. As a result, we just did it ourselves, bit by bit.

**Data Connections:** In total, we have integrated 1,150 [data connection sources](https://www.palantir.com/docs/foundry/data-connection/core-concepts/index.html) and nearly 24,000 [syncs](https://www.palantir.com/docs/foundry/data-connection/set-up-sync/index.html/) relevant to the Combatant Commands and Services spanning warfighting, personnel, logistics, operations, intel, manning, training, and equipping systems. Our software provides more than just a data dump of rows and columns, but instead an object-oriented view of the world — the Ontology — reflecting which pieces of data are valuable and their relationship to one another. Such insight is available through our highly ergonomic [Ontology SDK](https://www.palantir.com/docs/foundry/ontology-sdk/overview/index.html) and [APIs](https://www.palantir.com/docs/foundry/api/index.html).

**Who is OSDK for?** Government programs, defense companies, and individual builders with ***authorized*** access to relevant programs can use OSDK to enable their applications to securely search, retrieve, and enrich their associated data. This allows customers to avoid the trials and tribulations of connecting to the dozens to hundreds of source systems that make up any individual program (e.g., Army Vantage).

With just four lines of code, the defense tech ecosystem can take advantage of all the data we have curated over 20 years of data integration.

![](https://miro.medium.com/v2/resize:fit:1400/1*Nss-4hmM3U29XBOgdTLj8A.png)

**Beyond Data Connections:** More than providing ease of connections to data, OSDK enables rapid development of applications by accessing the ontology with minimal code required. A better developer experience translates to better applications and faster feedback loops with operational users. “Digital transformations” are composed of the individual success stories and outcomes from solving specific problems, whether that’s vessel tracking with a pattern of life algorithm, or using predictive analytics to inform the rate of ammunition depletion in Ukraine. OSDK enables developers and operators to solve these specific problems, without requiring end-to-end use of Foundry. We’ve isolated the Foundry ontology and made it easy to [use OSDK in React applications](https://www.palantir.com/docs/foundry/ontology-sdk/bootstrapping-typescript/index.html), providing full control into your frontend and backend.

**Vendor Lock-In Avoided:** OSDK eliminates vendor lock on both top (the application layer) and bottom (the data layer). On top, new applications can be developed and deployed that are interoperable through the Ontology API. This is the same mechanism that makes all Palantir products interoperable, and we’ve extended the capability to include any commercial and government built application. At the data layer, the switching cost away from Palantir is bounded to having another vendor or government program use the APIs to pull the data in their platform.

**Get Started:**
This capability has been used by Army and SpaceForce to build applications and provide extensibility. Some of our DoD SDK docs are shown below. For government agencies and qualified companies, we can provide a low-side environment that can be used to develop against the actual ontologies for targeted use cases with notional data. To express interest and learn more, email [Forge@Palantir.com](mailto:Forge@Palantir.com).

![](https://miro.medium.com/v2/resize:fit:1324/1*yJ7RjpoKDXdbcZgUrMB4oA.gif)

All data above is notional and for illustration purposes only.

## Coming Soon

**Witchcraft for Operating Complex Software:** Our next open-sourced project is Witchcraft, the tool we have used internally since 2016 to provide a zero-configuration application server. It streamlines operational challenges by defaulting to the right things with regard to logging, SSL, call tracing, HTTP/RPC semantics, application configuration, and authentication. We’ll provide libraries for audit logging that simplify compliance and lower barriers, as well as an online database upgrade framework that reduces developer toil and makes it practical to operate complex software in even more complicated environments. As a bonus, Witchcraft services automatically work with Apollo and FedStart.

**Access Controls and Data Sharing:** Palantir was founded shortly after 9/11 to provide products to the Intelligence Community. From Day 1, part of our core offering was the ability to share data securely. This means all of our products have been designed with security and data protection as foundational principles rather than an afterthought. As part of our roadmap, we want to make security capabilities available as a standalone licensed service to the ecosystem, including: 1) Authentication and authorization technology that supports Classification-Based Access Controls, Role-Based Access Controls, and Granular Access Policies (where policies are evaluated uniquely against the content of the data); 2) Support for facilitating secure cross-partner sharing, which is critical for effective collaboration with Allies; and 3) User and group management in compliance with defense standards, like CAC/PIV authentication, entitlement validation and approvals, and more.

## The Future

The capabilities described above are only the start of what we plan to provide the defense tech ecosystem. We are committed to enabling our customers and partners, where they want to, to leverage our hard-earned experiences delivering to the government so that they can focus their attention on the next generation of development.

Providing formal tools to enable the ecosystem is an acceleration and extension of our long held view, and builds on our legacy of [open source contributions and projects](https://github.com/palantir) and our promotion, mentorship, and support of [open standards with UAV companies](https://blog.palantir.com/the-open-standard-that-ensures-your-drone-is-a-major-player-on-the-battlefield-138e7e6158c4). This philosophy shapes every commit we make: from the future of our zero-trust DDIL application solution in a box, to our investments in Mixed Reality. At Palantir, every investment and roadmap has been re-explored not just through the lens of openness, but with the goal of accelerating the ecosystem as a whole, and in turn, creating more seats at the First Breakfast table.

*Read more from Shyam and others about the evolving defense innovation ecosystem on the* [*First Breakfast Substack.*](https://firstbreakfast.substack.com/)

### Authors

*Shyam Sankar, Chief Technology Officer, Palantir*

*Greg Little, Senior Counselor, Palantir*

*Madeline Zimmerman, Deployment Strategist, R&D Federal, Palantir*
