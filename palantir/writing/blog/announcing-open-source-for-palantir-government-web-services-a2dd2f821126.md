---
title: "Announcing Open Source for Palantir Government Web Services"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/announcing-open-source-for-palantir-government-web-services-a2dd2f821126"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2023-10-25"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "093c8e00053a6d911747641e803b138ea31f247cb107569bfd51d896e3a5263c"
raw_url: "https://web.archive.org/web/20251116160840id_/https://blog.palantir.com/announcing-open-source-for-palantir-government-web-services-a2dd2f821126?gi=c67fecafb490"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Announcing Open Source for Palantir Government Web Services

Author: Palantir
Published: Oct 25, 2023

![](https://miro.medium.com/v2/resize:fit:1400/1*041VbtIT_KIO5_Mtphmj5A.jpeg)

*Editor’s note: This is a follow-up post to* [*The Technical Annex: Announcing Palantir Government Web Services (GWS)*](https://blog.palantir.com/announcing-palantir-government-web-services-9fa1cdbbc6fc)*, which previewed some of our upcoming open source offerings for GWS. Over the next few months, we’ll be sharing our most compelling open source tooling to accelerate builders in the defense tech ecosystem. First up:* [*Policy Bot*](https://github.com/palantir/policy-bot) *for compliant change management.*

## Why Open Source?

The bar for software supporting warfighters is high. The expectation is that software should be always available, everywhere, across 100,000+ heterogeneous environments, from beefy classified data centers to [Replicator](https://www.defense.gov/News/News-Stories/Article/Article/3518827/hicks-discusses-replicator-initiative/) robots, from cloud to edge. Building, deploying, and sustaining the infrastructure and applications to turn these expectations into reality is a job for the entirety of the defense tech ecosystem. To contribute to this mission, we’ll be open sourcing two categories of capability:

1. General utilities that get defense tech companies to scale faster, from building secure software applications to streamlining the operation of complex software with a zero-configuration application server.
2. Technologies that continue to reduce lock-in and lower customer switching costs. The government should always be able to adopt the best solution while maintaining the ability to operate the infrastructure and access their data without paying a license should they choose to walk away.

Over the past twenty years, Palantir has made massive contributions to open source. Spark did not initially support Kubernetes. We contributed code to facilitate compatibility so Spark could autoscale and the full value of the cloud could be realized. And we have over [220 open source](https://github.com/orgs/palantir/repositories?language=&q=&sort=stargazers&type=all) GitHub repositories. These repos represent more than just a list of features — in aggregate, they are transformational building blocks for companies to better serve the warfighter. The first of these building blocks we want to highlight is [Policy Bot](https://github.com/palantir/policy-bot) for compliant change management.

## Policy Bot

For companies serving our nation’s most critical institutions, strict compliance is a non-negotiable. At the same time, providing software solutions at speed is paramount. [**Policy Bot**](https://github.com/palantir/policy-bot) **is an open sourced GitHub app that enforces approval policies on pull requests, removing the bottlenecking on specific reviewers to make software development compliant, without sacrificing speed.**

Palantir uses Policy Bot to develop software in line with the government’s DevSecOps best practices and as part of our change management process for compliance with FedRAMP, IL5, and IL6. Specifically, Policy Bot enables fulfilling the following controls required for these certifications while retaining a fast release cadence:

- [CM-3](https://csf.tools/reference/nist-sp-800-53/r5/cm/cm-3/) — Configuration Change Control
- [CM-3(1)](https://csf.tools/reference/nist-sp-800-53/r5/cm/cm-3/cm-3-1/) — Automated Documentation, Notification, and Prohibition of Changes
- [SA-10](https://csf.tools/reference/nist-sp-800-53/r5/sa/sa-10/) — Developer Configuration Management

Policy Bot has multiple corporate contributors outside of Palantir. We hope [First Breakfast](https://blog.palantir.com/from-last-supper-to-first-breakfast-cb971128b0bf) companies find it helpful in continuously delivering impact at scale for their customers.

## **Technical Details**

One of the basic requirements of any compliance regime is that any change, whether to software or to infrastructure, requires review before moving to production. Given that Palantir follows infrastructure-as-code practices, this process almost always takes the form of a [code review](https://medium.com/palantir/code-review-best-practices-19e02780015f).

Requiring code reviews sounds like a simple problem to solve, but as we surveyed development teams with different workflows, the requirements became more nuanced. For example:

- Changes targeting specific branches, like a staging branch, do not require review.
- Certain types of changes may need additional approval from Information Security or Legal teams.
- Certain types of changes, like to documentation, are pre-approved and do not need review.
- When configuration for multiple environments is centralized in a single repository, developers should be able to change their respective environments (identified for instance by sub folders within the repository) with peer approval, without blocking on approval from a DevOps team member.

Failure to automate any of these conditions can slow developers down, forcing them to seek out and interrupt others for approval and needlessly delaying changes. When teams are geographically distributed or busy with other work, it could take days to get a change merged.

We initially looked to GitHub’s existing tooling for a solution, but there wasn’t anything granular enough to meet our constraints. Instead, we built our own approval tool that integrated with GitHub.

Policy Bot defines approval conditions by combining multiple *rules* with logical and/or operators. Each rule has *predicates* that determine when it applies. For instance, the following policy approves a pull request if a member of the DevOps team approves *or* if the pull request only changes test files:

![](https://miro.medium.com/v2/resize:fit:1400/1*M67Kyk2KyXwUPxwLOvClsA.png)

Other supported predicates allow users to express rules concerning the author of the pull request, the target branch, and the contributors.

Policies are defined in a YAML file in each repository, making them subject to the same approval conditions as regular code. While policies are designed to be human-readable, understanding the state of each rule for a certain pull request can be challenging. That’s why Policy Bot also provides a UI showing the status of all rules:

![](https://miro.medium.com/v2/resize:fit:1400/1*M32skVrQaTiJvgX_I81KpQ.png)

Policy Bot shows us that often only minor adjustments are needed to remove significant barriers to productivity. Users can continue to use tools they are familiar with and the DevSecOps teams can focus on actual problems instead of rebuilding existing functionality.

Palantir’s software development continues to be greatly aided by open source offerings, and we in turn remain committed to contributing to the open source community. As we formalize the tools we’re making freely available to the defense tech ecosystem, we encourage you to try them out and share feedback with us at [forge@palantir.com](mailto:forge@palantir.com).
