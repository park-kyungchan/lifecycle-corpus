---
title: "Palantir HyperAuto — Not Just An ETL"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/palantir-hyperauto-not-just-an-etl-7ab19e081477"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2022-03-18"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "8cefb24a05f5fe6a9e4fb54df88d0f4754d9c9067dfb9fe6896175d0c6dfced8"
raw_url: "https://web.archive.org/web/20251115175402id_/https://blog.palantir.com/palantir-hyperauto-not-just-an-etl-7ab19e081477?gi=b5484b0aec18"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Palantir HyperAuto — Not Just An ETL

Author: Palantir
Published: Mar 18, 2022

![](https://miro.medium.com/v2/resize:fit:1400/1*vbebdOX0LzJ1wXGeim0ejw.jpeg)

Having access to the right data at the right time to make the right decision is absolutely critical to modern enterprises. Data improves resilience to macro-shocks and can help businesses adjust with agility to changing market dynamics — to not only survive, but thrive in times of uncertainty. If organizations could unlock and operationalize this data, they could make better decisions, find opportunities for cost savings, save on resources, and in some cases, avoid massive waste in operational spending.

Historically, the most accessible way of doing this was by employing an ETL (Extract, Transform and Load), such as Informatica or open-source on Apache Nifi. ETLs fit between raw data sources and an operational data warehouse, extracting data from these sources, performing routine, manual transformations and depositing the results into a repository — which, in turn, fed visualization tools like Power BI or Tableau.

## What’s an ETL?

![](https://miro.medium.com/v2/resize:fit:904/1*JBx0wKfrnQsiRZQBg0hKPA.png)

Extraction is the art of bringing data into a system. This can often be the most time-consuming step. The ETL must be manually programmed and reprogrammed to integrate data from hundreds of different legacy systems, file types and data structuring paradigms. Some organizations have millions of tables to extract.

Transform involves cleansing the data, sorting the data, and combining it into a logical framework. This can be intensive for data engineers since they are tasked with custom-coding a lot of these transformations and applying unique rules to check for quality.

Load is the final step where the ETL takes that transformed data and loads it into its end destination . Load can be completed in batches or all at once. The amount of information you are loading will determine how much time and compute this process takes.

**Common ETL Use-Cases**

Marketing and Sales Data Integration — pull web analytics or salesforce data into one place to better optimize persona-level marketing and understand granular audience analytics.

Database Replication — for data resilience and redundancy, ETLs are often used to create a backup of key data in case something happens to the original

Business Intelligence — pull data from across your systems to feed BI tools and workflows, including visualization and reporting.

Ensure Data Quality- through data profiling and standardization, deduplication, data enhancement, data cleansing and verification, ETLs force organizations to take a hard look at the data living in legacy systems.

## **Where can it feel limited?**

**Extract** — this step alone can take months, even years, with traditional ETLs, depending on how much data the ETL is processing. In some cases, this is millions of tables across 20–30 different systems.

**Transform** — Because transformations must be often be custom-coded and validated by software engineers or developers, ETLs can introduce significant overhead and redundant, time-consuming work for your engineering team — whose talents are better spent analyzing and operationalizing data, rather than building custom pipelines.

**Load**- the process ends here. You load the transformed data into an end system, but what comes next? How do you gain value from the data? An entirely separate process is needed to bring business value from the data you just ran through the ETL.

## **That’s why we built HyperAuto.**

At first glance, you might think HyperAuto is just another ETL, but we’ve taken this foundation several steps further to help accelerate your time to value from months to days, even hours.

HyperAuto already works out-of-the-box for many well-known ERP and CRM systems and can easily be extended to work for most other structured data sources of your choice. HyperAuto is able to extract data from source systems of your choice. However, our software-defined data integration technology, automates the transformation process as much as possible. With HyperAuto, your engineers no longer have to hard-code data pipelines and do the labor-intensive support work to maintain these transformations. Of course, teams still have the ability for customization, but this time-intensive process has been productized and automated.

As part of these transformations, HyperAuto automatically generates an ‘ontology’ using the data, giving users readable objects that anyone in your business can interact with and understand. This ontology enables the business to start using your data to its fullest potential as quickly as possible. You can then load this mapping into the visualization tool of your choice.

As mentioned previously, having data at your fingertips, while critical, is really just the first step. The most important part of data is what you do with it. With a traditional ETL you may load your data to the final destination, but now your original sources are out-of-date. HyperAuto includes state-of-the-art write-back to original systems, so all data is current.

At Palantir we know the richest and most flexible downstream applications of data integration rely on [starting from the most granular source data](https://blog.palantir.com/trust-in-data-palantir-explained-4-c2adcdc31325). We’ve automated as much as possible allowing the metadata to take charge — it can power dynamic data pipeline generation, slashing the overheads of manual data integration now *and* in the future. This can help you build a highly extensible knowledge framework and help close your organization’s operational loop.

![](https://miro.medium.com/v2/resize:fit:1400/1*WygjCqoT7vbjKP_kV1XfIg.jpeg)
