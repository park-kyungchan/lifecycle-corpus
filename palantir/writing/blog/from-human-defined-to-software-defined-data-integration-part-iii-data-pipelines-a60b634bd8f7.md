---
title: "From Human-Defined to Software-Defined Data Integration — Part III, Data Pipelines"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/from-human-defined-to-software-defined-data-integration-part-iii-data-pipelines-a60b634bd8f7"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2021-11-08"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "f4077d366709b5efa1b6a6c94550ac353267d39bf9e0b4040547dc174f96001d"
raw_url: "https://web.archive.org/web/20221205211700id_/https://blog.palantir.com/from-human-defined-to-software-defined-data-integration-part-iii-data-pipelines-a60b634bd8f7?gi=abe7b75442a"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# From Human-Defined to Software-Defined Data Integration — Part III, Data Pipelines

Author: Palantir
Published: Nov 8, 2021

*Editor’s note: This is the third in a four-part series of posts exploring the origins, capabilities and impact of Palantir’s* [*Software-Defined Data Integration*](https://www.palantir.com/explore/hyperauto/)*. Explore* [*part one*](https://blog.palantir.com/from-human-defined-to-software-defined-data-integration-part-i-42a35c568731) *and* [*part two*](https://blog.palantir.com/from-human-defined-to-software-defined-data-integration-part-ii-data-discovery-489ad40de902)*, and stay tuned for the* [*series finale*](https://blog.palantir.com/from-human-defined-to-software-defined-data-integration-part-iv-impact-719ce3b0d4f3)*.*

The phrase “data pipelining” might conjure mental images of supreme efficiency and organization: a neat grid of interlacing infrastructure seamlessly transporting packages of zeros and ones. Far afield from the mudslinging mess of pipelining oil, you might think.

Just the contrary, writing data pipelines (like building real pipelines) is slow, messy and expensive. Data engineers must be highly knowledgable not only in the practice of pipeline development, but also the intricacies of the source systems they are connecting. For the most complex data landscapes, this amounts to engineers needing to understand the relationships between tens (or hundreds) of source systems, design ways to harmonize distinct schemas and models, and constantly adapt their pipelines in response to changes in said schemas, or changing needs of end-users.

In other words, a colossal undertaking; and one that too often results in a patchwork of unmanageable pipelines that are (a.) expensive in both time and money to upkeep, (b.) inaccessible to non-technical users, and (c.) maintained by tribal knowledge and continuous support from large teams, who could be better deployed elsewhere.

At [Palantir](https://www.palantir.com/), we saw this problem stymie crucial business objectives at companies of all sizes, and across all industries. Even with the best-in-class data integration capabilities of [Palantir Foundry](https://www.palantir.com/platforms/foundry/), the work of assembling production-ready pipelines required a huge amount of manual effort, expert knowledge, and continued maintenance.

Software-Defined Data Integration was the answer.

![](https://miro.medium.com/max/1400/1*g3JF8iXlyVYYz25rMmfk-A.jpeg)

The [previous post in this series](https://blog.palantir.com/from-human-defined-to-software-defined-data-integration-part-ii-data-discovery-489ad40de902) explored SDDI’s innovative approach for processing source metadata across systems and how this facilitates end-user exploration of data before integration. SDDI pairs this capability with a modularized pipeline generation product, a suite of data harmonization tools, and an intuitive user interface for easy deployment and maintenance.

Together, these offerings enable users of Foundry SDDI to take advantage of intelligent automation that all but removes the need for data pipelining, unblocking projects in days that may have previously taken years and simplifying their maintenance to a control panel UI.

Let’s break it down:

### Pipeline Generation

SDDI generates complete, efficient pipelines out-of-the-box. It intelligently reads the shape of data and change data capture artifacts to adapt pipeline generation to the specifications of the source systems, all while administering frequent data health and data accuracy checks. The finished pipelines ship with source-specific cleaning logic and honor the locale settings of the source system.

### Metadata Inference

Using our approaches to source metadata inference across the entire data landscape connected to Foundry, SDDI learns from the shape of the source data and adapts the dynamic pipeline generation to that shape. Rather than being prescriptive, it seamlessly adapts to business-specific customizations to the data landscape, without expensive additional maintenance or intervention.

### Data Harmonization

Using the same inference methods, SDDI can determine or recommend matches between datasets across different source systems, such as Oracle NetSuite, SAP S/4HANA, or Salesforce Sales Cloud. Users simply confirm or reject SDDI’s recommendations for resolving entities, enabling a simple, scalable way to combine hundreds of disparate sources into a single semantic layer.

### Business Knowledge

SDDI is encoded with more than a decade of data integration expertise across industries, workflows, and end-users. We’ve codified these learnings into the platform itself, meaning users can select from a collection of common use cases such as Inventory Management or Value Chain Visibility to be automatically prepared and configured. These rules are source agnostic and SDDI provides intelligent mapping recommendations to make it easy to enable this business logic, no matter the underlying data.

> “Each problem that I solved became a rule, which served afterwards to solve other problems.” — Rene Descartes

### Encoded Learning

Not only does SDDI come with encoded knowledge, but it enables continuous customization and feedback by providing a framework for users to catalogue their own business logic. This allows users to solidify tribal organizational knowledge as product, compounding returns over time. SDDI intelligently leverages this to continuously improve and deliver pipelines tailored to the specific organization’s needs.

![](https://miro.medium.com/max/1400/1*fyQ9-Ue3h_KpG540VtrjRA.png)

*In data lakes or warehouses, you often find tables in the form shown under ‘Raw data’; at best, they’re a cryptic puzzle; at worst, they make it impossible for teams to make data-driven decisions.*

### User-Friendly Interface

The entire offering is driven by a simple user interface, meaning users of all technical abilities can collaborate and co-develop. While specific plugin points are designed for more complex development as needed, the whole pipeline can be managed in a few clicks. Selecting what data to process, tuning performance and resource usage, adjusting parameters to modify the behavior of the pipeline, and much more can all be done using point-and-click dynamics.

## Conclusion

The process to go from lakes or warehouses of raw, unprocessed data to data-informed decision-making can be extraordinarily complicated, and costly. However, with Palantir’s Software-Defined Data Integration, most of this overhead is automated away — empowering organizations to focus instead on modeling their data, testing scenarios and making informed decisions based on accurate, real-time data.

In part four of this series, we’ll showcase how our partners are unlocking unprecedented value at pace with SDDI.

*Looking to learn more about SDDI?* [*Download the new whitepaper.*](https://www.palantir.com/explore/sddi-insights?utm_source=medium&utm_medium=blog&utm_campaign=sddi&utm_id=part-1&utm_term=q4+2021)
