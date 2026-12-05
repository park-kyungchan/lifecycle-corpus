---
event: devcon5
index: 8
video_id: 0tdfM8SIbz8
title: "Deep Dive: Interoperability at Scale with the Multimodal Data Plane | DevCon 5"
url: https://www.youtube.com/watch?v=0tdfM8SIbz8
duration: 18:13
session_type: deep-dive
speakers:
  - name: Ted
    role: co-leads the data plane group
products: [Foundry, AIP, Multimodal Data Plane (MMDP), Virtual Tables, Iceberg, Furnace, SQL Studio, Ontology SQL, Pipeline Builder, Ontology, Ontology Manager, Workshop, AI FDE, MCP]
organizations: [Databricks, BigQuery, Snowflake, Palantir]
summary: Ted, who co-leads the data plane group, introduces the Multimodal Data Plane (MMDP) as the open data and compute architecture beneath Foundry and AIP, organized into core, storage and compute pillars. He deep dives on two areas. First, the new SQL console, the Furnace dataset query engine, and SQL functions, with a demo from a dataset query to an ontology function, plus a roadmap of integrations. Second, federated compute, including a deep Snowflake integration that lets Foundry-authored Pipeline Builder transforms run on Snowflake over Iceberg tables.
keywords: [multimodal data plane, mmdp, sql console, furnace, ontology sql, sql functions, federated compute, virtual tables, iceberg, snowflake, single-node compute, spark, pipeline builder, interoperability]
source: palantir/raw/talks/devcon5/transcripts/devcon5-08-0tdfM8SIbz8.md
corrections: 6
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Deep Dive: Interoperability at Scale with the Multimodal Data Plane | DevCon 5

## TL;DR
- The Multimodal Data Plane (MMDP) is Foundry's open data and compute architecture for structured data, unstructured data, media, time series and streams, designed to avoid lengthy migrations or replatforming.
- MMDP has three pillars: core (orchestration and governance, data lineage, pipeline management, security), storage (interoperability, with Virtual Tables and native Iceberg tables) and compute (flexibility).
- A new SQL console runs queries on datasets and ontologies, supports CREATE TABLE materialization via a build, saves worksheets as Compass resources, and can publish SQL functions in one click.
- Furnace decouples SQL syntax from the execution engine so queries can be routed to the best compute without breaking user queries.
- Foundry now integrates deeply with Snowflake: with Iceberg input and output tables, Pipeline Builder transforms can run on single-node compute, Spark or Snowflake.
- Planned SQL integrations include Workshop, SQL object sets, reports, stored procedures, SQL enterprise pipelining and data catalog.

## Outline
1. [00:00-01:07] Introduction and what MMDP is
2. [01:07-03:55] The three pillars of the data platform
   2.1 [01:15-01:53] Core: orchestration and governance
   2.2 [01:53-03:08] Storage: interoperability
   2.3 [03:08-03:55] Compute: flexibility
3. [03:55-11:16] Deep dive: SQL
   3.1 [04:02-05:23] The SQL console and why SQL
   3.2 [05:23-06:39] Fast by design, Furnace, and agents
   3.3 [06:39-07:54] Integrations matter more than the editor
   3.4 [07:54-10:07] Demo: from datasets to an ontology function
   3.5 [10:07-11:16] SQL roadmap
4. [11:16-17:45] Deep dive: federated compute
   4.1 [11:16-12:28] Where MMDP sits in AIP
   4.2 [12:28-14:10] From Spark to compute optionality
   4.3 [14:10-15:21] Federated virtual table transforms
   4.4 [15:21-16:15] Snowflake integration
   4.5 [16:15-17:45] Demo: Pipeline Builder on Snowflake
5. [17:45-18:13] Closing

## Transcript

### [00:00-01:07] Introduction and what MMDP is

[00:04] **Ted:** Hello, everyone. Thank you very much for coming. Today, I'm going to talk to you about the latest and greatest in the Multimodal Data Plane. But before I explain what that is, I'll quickly introduce myself. I'm Ted. I co-lead our data plane group. Broadly speaking, we look after all of the core data platform features within Foundry.

[00:27] **Ted:** A lot of you are probably thinking, off the bat, what is a Multimodal Data Plane? It's our open data and compute architecture that allows you to integrate, manage, and ultimately extract value from your data. It supports structured data, unstructured data, media, time series, and streams. At the crux of it all, we want to provide this without requiring you to do lengthy migrations or expensive replatforming efforts. Everything should just work seamlessly. In a single phrase, it's the foundation of our AI platform.

### [01:07-03:55] The three pillars of the data platform

[01:07] **Ted:** In more concrete terms, let me give you an overview of some of the products that fall into MMDP. You can broadly break the data platform down into three pillars. In the core, we have features that run across the entirety of Foundry and AIP. These are based around orchestration and governance. They provide functionality like data lineage, our enterprise pipeline management tooling, and, of course, our best-in-class security model. They're absolutely core to the development of MMDP. Whether we're building interoperability with external platforms or extending the feature set of our internal data platform, these are always critical, and we never compromise.

[01:53] **Ted:** On the left, you can see we have storage. The theme here is interoperability. Whether data is stored externally or stored within the platform, all of our products should work seamlessly, and there should be no gaps. The most popular product that encompasses this to date is Virtual Tables, which allow you to store references to externally stored data sets. These could be in platforms like Databricks, BigQuery, or Snowflake. All of our analytics, pipeline, and ingestion into Ontology features work seamlessly with these as if they were natively hosted data sets.

[02:33] **Ted:** A more nascent project is our undertaking of providing native Iceberg tables. The key motivator for this was to unlock the interoperability features that Iceberg brings as an open standard. On top of this, we get a bunch of extra really cool features in the platform and some pretty nice performance upgrades, too. These two interoperability plays are on top of our core multimodal data architecture, which we get from media sets, streams, and data sets, all of which can power multimodal models in the platform.

[03:08] **Ted:** Finally, on the right here, I have our compute pillar. The theme here is flexibility. In the platform, we allow you to choose the most appropriate compute for the job. For real-time processing, you can use Flink on top of streams. For low-latency, hyper-efficient batch transformations, you can use our single-node compute engine offerings. For really big data, you can utilize Spark. On top of these in-platform offerings, we allow you to push down compute to external systems through our federated compute. A more recent area of investment has been SQL. We undertook this as a way of exposing Foundry compute in a way that was more familiar to more users, helping make the whole platform more accessible.

### [03:55-05:23] Deep dive: the SQL console and why SQL

[03:55] **Ted:** Today, I'm going to do a real deep dive on two of these: federated compute and SQL. We're going to start with SQL.

[04:05] **Ted:** Our investments in this space run really deep in the platform, but the primary thing that you're going to notice will probably be the new SQL console. It looks like a pretty standard SQL editor, and it's very lightweight and minimal. It allows you to run queries on both datasets and ontologies. It allows you to create and update tables, and it allows you to save these analyses in worksheets in your Compass file tree.

[04:33] **Ted:** The question that you might ask off the bat is: why do we care so much about investing in SQL? Well, SQL truly is the lingua franca of data. By allowing users to work with ontologies and datasets with SQL, we fully democratize access. There's no Palantir syntax, no special jargon, no custom tool chains required. I can't count the number of times where I've been on site with a customer, or I've spoken to a guardian [?] at previous DevCons, and they've told me that an org of data scientists and data engineers have an entirely SQL-based tool chain, and when they have to migrate to Foundry, this causes friction. These are the kind of barriers that we're looking to remove and allow you to extract as much value as possible from AIP.

### [05:23-06:39] Fast by design, Furnace, and agents

[05:23] **Ted:** Another major benefit of SQL is that it's fast by design. Its simplicity allows editors to stay lightweight and snappy, and it allows engines to perform very, very well. To fully leverage this, we've built out two new query engines: one for datasets and one for ontologies. In the dataset case, we have Furnace, and this decouples the SQL query syntax from the underlying execution engine. This has two main benefits. The first is that we can use heuristics to route to the most appropriate compute possible. It also means that we can pick up on the latest and greatest in query engine technology without breaking user queries.

[06:05] **Ted:** The final and perhaps the most exciting benefit of adopting SQL is that it's perfectly suited to an agentic world. LLMs have long proved that they're really good at writing SQL queries. This will come as no surprise to anyone who's used AI FDE or the Foundry MCP server, as a SQL tool gets used incredibly extensively in both. As we invest in the actual behaviors that we support through SQL, we're unlocking more functionality in a syntax that is very well supported by these models.

### [06:39-07:54] Integrations matter more than the editor

[06:39] **Ted:** So, a SQL editor. It's not particularly revolutionary, right? Well, that's right, and this is why I said our SQL investments run deep. The SQL console is just an interface, but it's not the reason you should be getting excited about SQL in Foundry and AIP. This is a reflection on what we've known here at Palantir for a long time, which is that a SQL editor on its own is a useful tool, but it doesn't provide value in production workflows.

[07:10] **Ted:** What you should instead be excited by is the integrations that we're building out. Yes, you can analyze ontologies and you can analyze datasets, but more importantly, you can power agents. As I already said, it's used extensively by AI FDE and the Foundry MCP server today, and as we add more and more functionality, it's going to allow agents to interact with the platform in an idiomatic way. We allow you to transform data in place for the first time in Foundry, which unlocks new rapid prototyping flows. And finally, we shipped SQL functions, which allow you to define functions on top of your Ontology in SQL, providing a new and [transcript gap].

### [07:54-10:07] Demo: from datasets to an ontology function

[07:54] **Ted:** I have a short demo that runs you through the suite of features. As you would expect, we're able to run some queries here, which look at data sets in our platform. We can load up a worksheet that has some saved analysis and run through these queries. As I said, these worksheets are Compass resources, so they can be shared between you and your colleagues. We can then take advantage of an all-new feature: the ability to run a CREATE TABLE statement and materialize the results of a query. This was never possible in an interactive interface like this before. You'll see that, under the hood, it still just runs a build, meaning it's fully integrated with our orchestration and governance. Things like data lineage work exactly as you would expect.

[08:38] **Ted:** In the video, I go on to build an object type off of the table that I just created. The reason I'm doing this is so I can show off some of the Ontology SQL functionality, but I've sped it up here for convenience. I wanted to keep the whole video without any breaks, just so I could show you how easy it is to go from analyzing datasets, to transforming your data into the shape to ingest into the Ontology, bringing it through to the Ontology, and then going on into the app-building, AI, and ultimately value-creation layer of the platform.

[09:12] **Ted:** You can see, from Ontology Manager, we have the same SQL console interface, only this time we have ontology resources in our Explorer. I can, once again, run interactive queries on top of this. You can see here that I do a basic filter just to get a single row from the object type. When I'm happy with my analysis, I can save it in a worksheet. There are actually two states of the worksheets. There's a draft state, which is private and auto-saves and allows you to iterate on some analysis. When you're happy with it, you can save it as a fully fledged file. Once saved, we can publish a function. It literally takes one click, a few fields, and you're ready to go. This function can then be used from Workshop, actions, whatever you want. I think this is particularly exciting as it's one of the fastest ways to get through to that app-building layer of the platform.

### [10:07-11:16] SQL roadmap

[10:07] **Ted:** Hopefully, based on what you've seen, you're excited. But I want to tell you that we're far from done. As I said, we want to make SQL a fundamental building block in the platform that allows you to leverage the full AIP ecosystem. As such, we have many more integrations to build. Firstly, we want to build a Workshop integration to allow you to leverage SQL queries and SQL analysis from AIP applications. We want to add support for SQL object sets so that you can maintain the semantic layer of the Ontology on top of the output of your queries. We want to allow you to embed these analyses in reports so that you can create artifacts that are more meaningful than the raw data alone. We want to allow you to store procedures so that you can modularize pieces of logic and reuse them in multiple places. We want SQL enterprise pipelining capabilities to allow you to take these analyses and scale them into something for production workflows. And finally, we want integrations in our data catalog to give you a new way of exploring your data.

### [11:16-12:28] Deep dive: where MMDP sits in AIP

[11:16] **Ted:** The next thing I wanted to talk about was federated compute. I really like this diagram, as I think it's a good representation of how a lot of Palantirians think about AIP. At the top layer, we have the Ontology, which forms the foundation of our value and decision-making layer. That's what's powering agents, automations, and apps. Below that, in the core, we have governance and orchestration, and this is what allows you to deploy and run these applications at scale. And then in the foundation, we have the Multimodal Data Plane. This layer exists to get your data into the Ontology as quickly and as easily as possible. We recognize that to do that, it may mean taking advantage of existing resources in your organization, fitting seamlessly into the data architecture you already have set up, or working around existing barriers that exist in messy real-world situations. To power the Multimodal Data Plane, we have both in-platform compute and federated compute.

### [12:28-14:10] From Spark to compute optionality

[12:28] **Ted:** A few years ago, our data platforming capabilities looked something like this: you had a Foundry dataset input, you could define a transformation on that, which would run in Spark, and you would output to another Foundry dataset. Spark was a pretty reasonable choice here. It can run at arbitrary data scale. It'll work for a 1 MB table, and it will work for a 1 PB table. However, a jack of all trades is a master of none, and the compute landscape has shifted significantly since Spark was originally developed.

[13:04] **Ted:** In recognition of this fact, we invested heavily in compute optionality in the platform. We added support for single-node compute engines like Polars, DuckDB, and DataFusion. This was in response to the fact that we now run in a cloud-native way, instead of running on commodity hardware, where we need to share the load of compute between a bunch of machines together. On top of that, advancements in GPU and CPU architectures have meant that the parallel processing that we can leverage on a single machine has greatly improved. As such, these single-node engines are able to deliver incredible performance and efficiency characteristics. Seeing the adoption across the fleet since we initially rolled this out has been amazing, and it's been particularly cool to see the latency-critical workflows that were previously not possible with batch compute, but can now be delivered with these single-node engines. If you would like to hear more detail about these offerings in particular, we did a deep dive on this last DevCon, which you can find on YouTube.

### [14:10-15:21] Federated virtual table transforms

[14:10] **Ted:** We built on this flexibility that we established with the option to choose single-node compute engines, and we extended the Virtual Tables primitive that existed in the platform. As I already mentioned, Virtual Tables allow you to store references to externally stored data. In the platform, they look just like a regular dataset. What we then did is we allowed you to define a transform on that data, just as you would be able to do with any other dataset. What was special is that the compute would run in the external source system. This shows our commitment to two things. Firstly, you're able to leverage whatever compute makes the most sense for your organization and use case. Secondly, it shows the commitment to fit with existing data architectures.

[15:02] **Ted:** There is one key problem with this architecture, though, and it's that the data and the compute must be collocated and federated. While in some cases this makes perfect sense, it has the downside that you're tightly coupled to whatever external system you choose.

### [15:21-16:15] Snowflake integration

[15:21] **Ted:** A more recent development is our deep integration with Snowflake, allowing you to leverage Snowflake compute on top of Foundry-defined transforms in the platform. As you can see here, with a Foundry Iceberg input table and a Foundry Iceberg output table, you now have the choice of single-node compute, Spark, or Snowflake. What's particularly special about this is that you can continue to leverage the orchestration, governance, and pipeline authoring features of Foundry while leveraging Snowflake's compute. For me, this is an incredibly energizing workflow to deliver on, as it really hits at the crux of what MMDP is trying to achieve: a truly interoperable data plane where there are no caveats, it's low-friction, and it's a real first-class offering.

### [16:15-17:45] Demo: Pipeline Builder on Snowflake

[16:15] **Ted:** I have a short video that shows you just how first-class this is. From a table, you can go to create a Pipeline Builder pipeline as you normally would. At the bottom, where you would normally select between Spark or single-node, you can also select to choose external compute. Here we set it up with an existing Snowflake connection. This connection just tells the pipeline where the compute should run. From there, you get a completely normal pipeline authoring experience in Pipeline Builder. This, to me, is what is so special about this offering. Pipeline Builder, in my opinion, is one of our most impressive applications. It's so strongly typed, it's so feature-rich, and there's really nothing else like it on the market. To be able to take advantage of this in your broader data architecture is a humongous win.

[17:08] **Ted:** In this case, we're just defining a really simple pipeline that filters down to a single row. As you can see, all of the normal pipeline capabilities, like preview, work exactly as they would with any other Pipeline Builder pipeline. When we go ahead and run this, you'll be able to see that the compute is running in Snowflake, and once that underlying query gets kicked off, we get a nice button that can take us to the external platform and show us where that compute ran.

### [17:45-18:13] Closing

[17:45] **Ted:** Just to round out the discussion, I wanted to frame how you should think about the data plane in the broader context of AIP today. Over the next two days, you're going to see a ton of really cool demos and products that make use of AI and agentic flows. But the success of all of these depends on your data, your ability to scale, and your ability to build. That is what we are here to deliver on.

## Key facts
| Fact | Value | Time |
|---|---|---|
| MMDP supported data types | Structured, unstructured, media, time series, streams | 00:43 |
| MMDP pillars | Core (orchestration and governance), storage (interoperability), compute (flexibility) | 01:15 |
| External platforms for Virtual Tables | Databricks, BigQuery, Snowflake | 02:16 |
| Native Iceberg tables | "More nascent project"; open standard interoperability plus performance upgrades | 02:33 |
| Compute options | Flink on streams (real time), single-node engines (low-latency batch), Spark (big data), federated compute | 03:19 |
| SQL query engines | Two new engines, one for datasets (Furnace) and one for ontologies | 05:36 |
| Single-node engines | Polars, DuckDB, DataFusion | 13:10 |
| Spark scale range | 1 MB to 1 PB tables | 12:47 |
| CREATE TABLE in SQL console | Materializes query results via a build, integrated with lineage | 08:19 |
| Worksheet states | Draft (private, auto-saves) and saved file | 09:34 |
| Snowflake integration | Foundry Iceberg input and output tables; compute choice of single-node, Spark or Snowflake | 15:33 |
| SQL roadmap | Workshop integration, SQL object sets, reports, stored procedures, SQL enterprise pipelining, data catalog | 10:28 |
| Prior talk | Single-node compute deep dive at last DevCon, on YouTube | 14:00 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:04 | multi-modal data plane | Multimodal Data Plane | high | Canonical product name |
| 06:18 | AIFDE | AI FDE | high | Canonical product name |
| 05:02 | a guardian | a guardian [?] | low | Unclear word (possibly a customer role or name); raw wording kept |
| 07:49 | providing a new and | providing a new and [transcript gap] | medium | Sentence cut off in raw (gap 07:49-07:54); not completed |
| 05:42 | ontology query engine | (not named) | medium | The ontology query engine is announced but its name is not captured in the raw text |
| 03:50-04:02 | overlapping lines at 03:50-03:59 | merged into one copy | high | Duplicate chunk-overlap text removed; mixed timestamp styles normalized |
