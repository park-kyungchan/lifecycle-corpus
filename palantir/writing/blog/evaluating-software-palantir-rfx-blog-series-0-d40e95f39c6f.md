---
title: "Evaluating Software (Palantir RFx Blog Series, #0)"
subtitle: "This series tackles the rarely simple and often messy solicitation process. We explore how organizations can better evaluate digital transformation software."
author: "Palantir"
source_url: "https://blog.palantir.com/evaluating-software-palantir-rfx-blog-series-0-d40e95f39c6f"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2022-10-03"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "8c6b29d580a11fa33df9c28741f6afe093f6e8002cb211de0c1ebf0315dbe43b"
raw_url: "https://web.archive.org/web/20251117010452id_/https://blog.palantir.com/evaluating-software-palantir-rfx-blog-series-0-d40e95f39c6f?gi=a3e6eb08c398"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Evaluating Software (Palantir RFx Blog Series, #0)

*This series tackles the rarely simple and often messy solicitation process. We explore how organizations can better evaluate digital transformation software.*

Author: Palantir
Published: Oct 3, 2022

![](https://miro.medium.com/v2/resize:fit:1400/1*aw_jENQWECVzWoJoPmLMHA.png)

Welcome to the RFx Blog Series, which explores the question: *how should commercial organizations evaluate digital transformation software*?

In this series, we use language commonly found in formal solicitations, including specific questions and functional requirements that can be inserted into a Request for Proposal (RFP). This isn’t because we love RFPs (though we do) or because RFPs are a great way to evaluate software (they’re not) — but because, for all their faults, RFXs are a fixture in the software community. We want to help companies do them better.

Published posts are linked below, or click [here](https://blog.palantir.com/tagged/Palantir-Rfx) to see all posts in the series.

1. [Ontology: Finding meaning in data](https://blog.palantir.com/ontology-finding-meaning-in-data-palantir-rfx-blog-series-1-399bd1a5971b)
2. [Data Connection: The first step in data integration](https://blog.palantir.com/data-connection-the-first-step-in-data-integration-palantir-rfx-blog-series-2-efd908a449bb)
3. [Data Pipeline Version Control: Tracking code & data together](https://blog.palantir.com/data-pipeline-version-control-tracking-code-data-together-palantir-rfx-blog-series-3-4d1783d548a2)
4. [Interoperability: The ins and outs of sharing data](https://blog.palantir.com/interoperability-the-ins-and-outs-of-sharing-data-palantir-rfx-blog-series-4-c984497ce42f)
5. [Operational Security: Enabling transparency, collaboration, and privacy](https://blog.palantir.com/operational-security-enabling-transparency-collaboration-and-privacy-palantir-rfx-blog-series-28062c37bea6)
6. [Privacy-Enhancing Technologies (PETs): An adoption guide](https://blog.palantir.com/privacy-enhancing-technologies-pets-an-adoption-guide-palantir-rfx-blog-series-6-b02dad56e9da)
7. [Making AI and ML Operational: The Modeling Objective](https://blog.palantir.com/making-ai-and-ml-operational-the-modeling-objective-b4024897a766)

## The RFx reigns supreme

Though there are many mechanisms commercial companies use to evaluate and acquire software (e.g., pilot, proof of concept, and bake-off), perhaps the most common is the RFx, a formal solicitation process in which an organization defines requirements (in an RFI, RFQ, RFP, etc.) and the vendor submits a proposal in response. RFXs are often combined with other evaluation mechanisms as part of a broader evaluation process (e.g. RFI → RFP → Pilot).

In theory, the RFx process is simple: the customer lists their requirements in a solicitation for vendors to meet as they are able. In practice, however, the RFx process can be very messy. For starters, it can be difficult to compile all the necessary requirements of a digital transformation project. There are many critical components of a software ecosystem, any one of which could lead to failure if improperly scoped or poorly delivered. Also, most RFXs are structured in ways that make it difficult for evaluators to gain an accurate and nuanced understanding of a vendor’s capabilities. Complex requirements are difficult to articulate in checklist format, and respondents are often asked to squeeze their answers into an arbitrary grading rubric (e.g. yes/no/needs customization), giving them an opportunity to declare themselves fully compliant when the reality is much more complicated.

## Common RFx pitfalls

Not all RFXs are made equal, and some common mistakes include:

- **Requirement(s) are vaguely scoped**. Overly broad requirements invite unhelpfully broad responses. Instead of asking “How is your solution scalable?” consider describing specific project needs in terms of number of users, data scale, performance requirements, etc., and ask vendors how their solution can meet those needs.
- **Requirements invite unprovable responses**. Many requirements lack accountability mechanisms with questions that invite affirmative responses. For example, “Does the solution provide enterprise-wide visibility for planning operations?” is unhelpful for evaluation purposes. Questions should demand responses that can be demonstrated in concrete ways, such as through past performance, a live software demo, or a pilot.
- **Complex requirements are reduced to numerical scale**. RFXs often grade responses on a numerical scale (i.e., 1 = out of the box; 2 = customization; 3 = planned for future development), with 1 being the preferred response. This rubric can be unhelpful or even detrimental to software evaluation given data schemas requiring customization are generally more effective and scalable than OOTB or fixed schemas. (See **Blog Post #1** for a deep dive into this specific issue.)
- **Scope of requirements are too business-oriented.** Given the many critical components of a data ecosystem and limited insights into those needs, RFx requirements might overlook or improperly scope crucial elements related to data modeling, governance, management, security, and other technical aspects — risking project failure.

## What makes a good RFx?

Through this RFx blog series, we explore how organizations can better evaluate digital transformation software and how acquisitions officials can ask the right questions in the right way to actually solve their identified problems.

Each post is informed by Palantir’s experience deploying technology into customer environments around the world over the past two decades. During this time, we have also responded to hundreds of RFIs and RFPs, and observed the various tactics vendors employ to gain an upper hand. In subsequent posts, we examine how companies can frame requirements that yield the most useful information for evaluators to assess the merits of a solution, and avoid requirements that may yield unhelpful or misleading responses. Throughout, we focus on some aspect of the technology stack required to create an effective data ecosystem, starting with the [Ontology](https://blog.palantir.com/ontology-finding-meaning-in-data-palantir-rfx-blog-series-1-399bd1a5971b).

This blog series should be seen as a living document that attempts to address these thorny questions and will hopefully result in more effective RFXs from the universe of customers, regardless of their specific mission and place in the digital journey.

## Let’s begin

The first post in the Palantir RFx Blog Series is called [**Ontology**](https://blog.palantir.com/ontology-finding-meaning-in-data-palantir-rfx-blog-series-1-399bd1a5971b). In it, we explore how ontologies unify, standardize, and enhance the data ecosystem, exploring the collection of tools and technologies that enable an organization to achieve more efficient data-driven operations in ways that are secure, transparent, auditable, and defensible.
