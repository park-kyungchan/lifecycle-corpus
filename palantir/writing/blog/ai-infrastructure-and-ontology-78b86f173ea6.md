---
title: "AI Infrastructure and Ontology"
subtitle: "Under the Hood of NVIDIA and Palantir"
author: "Palantir"
source_url: "https://blog.palantir.com/ai-infrastructure-and-ontology-78b86f173ea6"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2025-10-28"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "17020b1bc7db8c0cac1050ffd0ade000f6ec0a5198931697588fb40d7b6b249a"
raw_url: "https://web.archive.org/web/20251108085713id_/https://blog.palantir.com/ai-infrastructure-and-ontology-78b86f173ea6?gi=efb8fd87b5ad"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# AI Infrastructure and Ontology

*Under the Hood of NVIDIA and Palantir*

Author: Palantir
Published: Oct 28, 2025

![](https://miro.medium.com/v2/resize:fit:1400/1*CWjxJlThrZp6z_doqU6J2w.png)

## Turning Enterprise Data into Decision Intelligence

On Tuesday, October 28 in Washington, DC, NVIDIA founder and CEO [Jensen Huang announced our partnership](https://www.youtube.com/live/lQHK61IDFH4?si=eTyastqDJZP7IdOF&t=5114) and how we’ll be making NVIDIA models available through [Palantir AIP](https://www.palantir.com/docs/foundry/aip/overview) — and pushing [Ontology](https://www.palantir.com/docs/foundry/ontology/overview) to the edge through NVIDIA’s accelerated compute.

> *“Palantir and* [*NVIDIA*](https://www.nvidia.com/en-us/) *share a vision that puts AI into action, turning enterprise data into decision intelligence. By combining Palantir’s powerful AI-driven platform with* [*NVIDIA CUDA-X*](https://www.nvidia.com/en-us/technologies/cuda-x/) *accelerated computing and* [*Nemotron open AI models*](https://developer.nvidia.com/nemotron)*, we’re creating a next-generation engine to fuel AI-specialized applications and agents that run within the world’s most complex industrial and operational environments.“ — Jensen Huang, Founder and CEO of NVIDIA*

With this [new partnership](https://nvidianews.nvidia.com/news/nvidia-palantir-ai-enterprise-data-intelligence), Palantir and NVIDIA are delivering:

- **NVIDIA Nemotron Super:** NVIDIA’s SOTA agentic 49B parameter reasoning model, built using Llama, now runs on Palantir’s secure cloud infrastructure with NVIDIA accelerated computing and is available through the [Palantir Model Catalog](https://www.palantir.com/docs/foundry/model-catalog/overview).
- **NVIDIA NeMo Retriever:** NVIDIA’s SOTA embedding model can be leveraged via [Pipeline Builder](https://www.palantir.com/docs/foundry/pipeline-builder/overview), [Code Workspaces](https://www.palantir.com/docs/foundry/code-workspaces/overview/), and the [Ontology Toolchain](https://www.palantir.com/docs/foundry/dev-toolchain/overview/) in Foundry, providing developers with novel ways to create and improve their RAG and OAG (Ontology-Augmented Generation) workflows.
- **NVIDIA cuOpt Optimization Engine:** With support for linear programming and mixed integer linear programming, cuOpt allows customers to tackle inventory rebalancing, vehicle routing, and related supply chain challenges through an integrated NVIDIA + Palantir stack.

In short, we are enabling the integration of NVIDIA accelerated computing, NVIDIA [CUDA-X data science libraries](https://developer.nvidia.com/topics/ai/data-science/cuda-x-data-science-libraries), and open-source [NVIDIA Nemotron](https://www.nvidia.com/en-us/ai-data-science/foundation-models/nemotron/) models into Palantir platforms, making them available to customers in Foundry and AIP via the Ontology — with more [NVIDIA Blueprints](https://build.nvidia.com/blueprints) coming soon.

## AI That Moves at the Speed of Operations

This integration is already transforming enterprise operations. [Lowe’s, a Fortune 50 home improvement company, is among the first to tap the combined power of NVIDIA’s models and Palantir’s platform to revolutionize its supply chain optimization](https://www.youtube.com/watch?v=AsnE98temZo), moving from optimizing individual nodes once a week to continuous, dynamic optimization at a global level.

The potential goes even further. At NVIDIA’s GTC DC 2025, hundreds of attendees are seeing firsthand the potential for our partnership to optimize operations across industries, including critical healthcare processes that could save lives.

### The Potential for Turning Scientific Research into Action

Debilitating, devastating diseases are surrounded by complex infrastructure: prescriptions, insurance claims, treatment protocols, and more. Consider an organization that’s working to expand access to a critical medication but is frequently faced with the overwhelming challenge of synthesizing volumes of relevant data quickly enough — data that, without Foundry and AIP, might take too long to understand and act on.

The tight integration between NVIDIA models and the Palantir platforms can dramatically accelerate this effort by transforming complex PDF data, integrating it with other key sources, modeling the data, and building varied and critical operational workflows in a secure, accessible environment.

In a typical Foundry + AIP workflow, a developer might upload thousands of pages of PDFs into a Media Set, transform the data using Pipeline Builder, configure the Ontology and the complex relationships between Object Types and Actions, create agentic functions through AIP Logic, and build AI-driven operational applications.

Now, that same developer can also leverage NVIDIA Nemotron to build trustworthy AI agents with open-weight models (Nemotron Nano 2 9B, Llama Nemotron Super 1.5 49B, Llama Nemotron Nano VL 8B), datasets with trillions of tokens of pre-training and post-training data, and recipes for right-sized models that optimize for application and compute needs.

The organization that was struggling to keep pace with the volume of data can now rapidly synthesize and operationalize that research, ultimately getting critical medications to patients faster.

![](https://miro.medium.com/v2/resize:fit:1400/1*vEaAmrT_mdzA1twAaCOYSQ.png)

## Building American Technological Dominance

This work has never been more pressing in the race for American leadership. As Dr. Karp shared on Fox Business days ago:

> *“This is an American dream. It’s an American technology, and [we are partnering] with a crucial American company [because] we believe you need Ontology and chips to make this work.”*

This is a first-of-its-kind integrated technology stack for operational AI — one that includes analytical and operational capabilities, reference workflows, automation features, and customizable, specialized AI agents, all designed to accelerate and optimize complex enterprise and government systems. And with NVIDIA, a fundamentally US-centric organization that shares Palantir’s mission to re-industrialize the United States and bolster American manufacturing, we are proud to deliver the future.
