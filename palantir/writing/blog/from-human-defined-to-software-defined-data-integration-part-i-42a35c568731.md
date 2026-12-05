---
title: "From Human-Defined to Software-Defined Data Integration — Part I"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/from-human-defined-to-software-defined-data-integration-part-i-42a35c568731"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2021-10-12"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "c044f68b4b85275a4ed08e833389afc0587391a1a4675c127eff051f89c0bc73"
raw_url: "https://web.archive.org/web/20251116014000id_/https://blog.palantir.com/from-human-defined-to-software-defined-data-integration-part-i-42a35c568731?gi=69c9c42d7ceb"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# From Human-Defined to Software-Defined Data Integration — Part I

Author: Palantir
Published: Oct 12, 2021

*Editor’s note: This is the first in a four-part series of posts exploring the origins, capabilities and impact of Palantir’s* [*Software-Defined Data Integration*](https://www.palantir.com/explore/hyperauto/)*. Stay tuned for* [*parts two*](https://blog.palantir.com/from-human-defined-to-software-defined-data-integration-part-ii-data-discovery-489ad40de902)*,* [*three*](https://blog.palantir.com/from-human-defined-to-software-defined-data-integration-part-iii-data-pipelines-a60b634bd8f7) *and* [*four*](https://blog.palantir.com/from-human-defined-to-software-defined-data-integration-part-iv-impact-719ce3b0d4f3)*.*

At Palantir, we’ve spent the better part of two decades tackling some of the world’s most formidable data integration challenges alongside our customers — from [digitizing the electrical grid](https://blog.palantir.com/building-the-digital-grid-the-role-of-software-in-grid-resilience-729e219f568c) to [fighting child exploitation](https://blog.palantir.com/fighting-child-exploitation-with-big-data-86868bad559e) and [pursuing information dominance](https://blog.palantir.com/in-pursuit-of-information-dominance-f8e452469d04).

Time and again, we’ve experienced firsthand the frustration of business decision-makers and IT departments alike at trying to find, surface, and operationalize the right data to solve a pressing business problem. Questions that seem only logical and straightforward (i.e. “how much less does it cost to manufacture Product X vs. Product Y?” or “how long does it usually take for Product Z to arrive from our suppliers?”) prompt weeks, months or even *years* of technical road-blocks and data wrangling.

![](https://miro.medium.com/v2/resize:fit:2000/1*u4DwOS3T8VC_Z3XM3hi1qQ.jpeg)

Of course, we’ve evolved [our software products](https://www.palantir.com/platforms/) to alleviate much of this pain and time drain. However, until recently, the bulk of data integration work remained ‘human-defined’. Whether written by a [forward-deployed Palantir engineer](https://blog.palantir.com/a-day-in-the-life-of-a-palantir-forward-deployed-software-engineer-45ef2de257b1) or a resident data scientist at one of our partners, data was integrated based on code written by a human. This manual data integration was not only error-prone and time-consuming, but it presented a significant maintenance overhead, as the structure of the data inevitably changes over time.

Instead of continuing to spend precious time and resources doing the same work over and over, we decided to take a new approach.

> “Necessity is the mother of invention.”

We had already started working on a way of automating away the manual work of building data pipelines in 2019. Then, in early 2020, the pandemic hit and the world changed in an instant. Organizations needed to know, immediately, how COVID-19 impacted their workforce, [their supply chain](https://www.palantir.com/offerings/supply-chain/), their customers, and their finances. They didn’t have the luxury of weeks- or months-long data integration projects to find the answers. These questions were existential.

We set to work, rapidly deploying our fledgling integration solution at customers, existing and new, observing what worked and what didn’t, and refining our approach in real time.

We soon realized that our solution to automatically extract, transform and harmonize data from across existing systems could massively reduce the time and effort spent comprehending complex data landscapes. In some cases, we could do in hours what had previously taken months — a valuable upgrade even outside of the crisis we were helping to combat. In the midst of it all, the term “software-defined data integration” took hold for our solution and a set of guiding philosophies crystallized.

**Guiding Philosophies**

- **Integrate data from first principles:** the richest and most flexible downstream applications of data integration rely on [starting from the most granular source data](https://blog.palantir.com/trust-in-data-palantir-explained-4-c2adcdc31325). Using preprocessed data may feel like a shortcut, but doing so immediately narrows the scope of problems that could be addressed in the future.
- **Automate as much as possible:** metadata is as valuable as the data itself — it can power dynamic data pipeline generation, slashing the overheads of manual data integration now *and* in the future. A data pipeline, albeit one written by hand, is a form of automation; in dynamically generating that pipeline, you are *automating your automation*.
- **Build a highly extensible knowledge framework:** not everything can be automated, but learnings encoded as product will compound over time. Make it easy both to contribute knowledge *and* to review those contributions so as to maintain a high bar for quality.
- **Close the operational loop:** a first-class method for writing back to source systems ensures data-driven decisions result in concrete actions. So often, data only flows in one direction, but in a world that has moved from monolithic platforms to multi-system interoperability, bi-directionality is key.

Over the course of this blog series, we will expand on what we have learnt on this journey and how it has empowered our customers to do more with their data.

*Looking to learn more about SDDI?* [*Download the new whitepaper.*](https://www.palantir.com/explore/sddi-insights?utm_source=medium&utm_medium=blog&utm_campaign=sddi&utm_id=part-1&utm_term=q4+2021)
