---
event: devcon7
index: 7
video_id: 8DQPp2hp0xc
title: Data Sovereignty with Multi-Modal Data Plane | DevCon 7
url: https://www.youtube.com/watch?v=8DQPp2hp0xc
duration: 21:15
session_type: product-launch
speakers:
  - name: Ted
    role: Leads the data plane at Palantir
  - name: Zander
    role: Colleague of Ted on the data plane
products: [Foundry, Multimodal Data Plane (MMDP), Iceberg, Virtual Tables, SQL Studio, Pipeline Builder, Ontology, Pipeline Agents, Code Repositories]
organizations: [Palantir, Databricks, Snowflake, BigQuery]
summary: Ted and Zander explain data sovereignty in Foundry for the data and the compute and logic layers. The Iceberg catalog is now generally available, with branch schemas, transactional builds, managed maintenance, time travel and a compare tool demonstrated. For compute and logic, they cover one-click conversion between DataFusion and Spark in Pipeline Builder, Pipeline Agents that convert PySpark to Polars, adjudicated runtime upgrades, managed profiles and upcoming Serverless Python Transforms running a trivial job in 0.66 seconds instead of 22.
keywords: [data sovereignty, multimodal data plane, iceberg, virtual tables, pipeline builder, datafusion, spark, polars, pipeline agents, time travel, serverless python transforms, adjudication, open table formats]
source: palantir/raw/talks/devcon6-7/transcripts/devcon7-07-8DQPp2hp0xc.md
corrections: 8
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Data Sovereignty with Multi-Modal Data Plane | DevCon 7

## TL;DR
- Palantir models sovereignty in seven layers; this talk focuses on the data layer and the compute and logic layers.
- The Iceberg catalog is now generally available: open table format, tables in your own buckets with your own keys, REST spec and Arrow Flight SQL support, plus Virtual Tables for Databricks, Snowflake, BigQuery and cloud storage.
- Foundry adds branch-level schemas, transactional builds, incremental tracking, managed maintenance, time travel and a compare tool on top of Iceberg; ontology can be backed by Iceberg tables.
- Pipeline Builder can convert a pipeline between Spark and DataFusion in one click, and Pipeline Agents convert unstructured code such as PySpark to Polars with deterministic validation.
- Runtime upgrades use adjudication with fallback to the last successful version; Serverless Python Transforms cut a trivial single-node job from about 22 seconds to 0.66 seconds.

## Outline
1. [00:00-01:26] Introduction and the sovereignty model
2. [01:26-03:26] Data layer requirements and how Foundry meets them
3. [03:26-07:06] Iceberg catalog deep dive
4. [07:06-11:04] Demo: Iceberg tables, maintenance, time travel and compare
5. [11:04-12:41] Compute and logic layer requirements
6. [12:41-15:36] Pipeline Builder and DataFusion/Spark conversion demo
7. [15:36-17:22] Pipeline Agents
8. [17:22-19:02] Operational burden: adjudication and managed profiles
9. [19:02-20:40] Serverless Python Transforms
10. [20:40-21:15] Closing

## Transcript

### [00:00-01:26] Introduction and the sovereignty model
[00:00] **Ted:** Hello, everyone. Thank you so much for joining us today. My name's Ted, and I lead the data plane along with my colleague here, Zander. Today, we're going to talk to you about data sovereignty in Foundry with the multimodal data plane. So, Palantir models sovereignty in seven layers, with data at the bottom, and the knowledge that your organization ultimately runs on at the top. I think the most important question to answer off the bat is, why does any of this matter? Well, sovereignty means ownership over the value that your organization creates. It's alpha. If the data, logic, and decisions that power that alpha are locked into an external system, then so is your advantage. Each and every one of these layers is an opportunity for you to retain control or to lose it. Today, we're going to very specifically focus on the data and compute and logic layers. These are foundational in the stack. Everything above them depends on them. You cannot be sovereign over your models or your ontology if you aren't sovereign over your data or your compute and logic. For each of these layers, we're going to dive into what sovereignty requires, how Foundry fulfills that, and then we have a couple of specific examples to show you.

### [01:26-03:26] Data layer requirements and how Foundry meets them
[01:26] **Ted:** So, let's start with data. What does it actually take to be sovereign over your data? First, it needs to be stored in open table formats. Proprietary formats that only a single vendor can read are no good. As an extension to that, the data itself needs to be portable. It should be easy to move it elsewhere should you require to. You should be able to query existing data in place without having to do expensive copies. And finally, the data should be accessible to any tool through standard interfaces.

[02:06] **Ted:** I'm pleased to say that Foundry ticks all of the boxes. On the open table front, we recently made our Iceberg catalog generally available. For those of you who maybe haven't heard of Iceberg before, it's an open table specification that's supported by most query engines and most data platforms. On portability, we allow you to store those tables in your own buckets, and you can even choose to encrypt them with your own keys. On querying existing data in place, we have Virtual Tables. These allow you to store pointers to data in Databricks, Snowflake, BigQuery, or cloud storage, and not have to make duplicates of that data in Foundry at all. This means that Foundry and MMDP can fit very seamlessly into existing data estates. Finally, on the standard interfaces front, our Iceberg catalog follows the open source REST specification, and on top of that, we also support Arrow Flight SQL. So across those four categories, Iceberg came up in three of them. And I think it's worth doing a bit of a deeper dive on what makes Iceberg so critical to data sovereignty.

### [03:26-07:06] Iceberg catalog deep dive
[03:26] **Zander:** Thanks, Ted. I'm super excited to be able to say that the Iceberg catalog is now GA, and it's available to all of our users. But what is Iceberg, and why do we care about it? Apache Iceberg is an open table format that decouples the query engine from the underlying data. What that means is that you can bring your own engines, like Spark or Trino, Flink or DuckDB, or external systems, like Snowflake or Databricks, and query the same data with the same governance and underlying semantics.

[04:02] **Zander:** Iceberg also gives us a whole host of additional benefits that are worth talking about for a moment. Compaction of your data allows for granular control over the size of your Parquet files, allowing for true petabyte-scale tables. Row-level updates and deletes allow for novel new pipelining capabilities like CDC-style pipelines. Metadata parsing allows for very efficient queries and scans, making OLAP-style queries incredibly performant on the platform, especially when you're using SQL Studio. And exotic partitioning schemes allow users to have very granular control over the underlying layout of their data, again improving performance.

[04:49] **Zander:** But this is the tip of the iceberg. What we've learned as we've started to build out our catalog is that the specification lacks a lot of things that our users deserve in terms of the ergonomics of using these tables on the platform. Examples of those include transactional builds and not leaving tables in an undefined state just because they fail or run out of memory. Schemas per branch. The Iceberg specification doesn't natively allow us to mutate schema on a branch. That means adding columns, changing their types, or removing columns is something that is currently purely blocked as an activity that you can do on main. We've allowed the catalog to keep track of what a schema looks like on a branch, allowing you to really experiment with your data, figure out what you want it to look like in terms of the schema and the underlying files, and then merge your logic and data together.

[05:47] **Zander:** We've brought governance that should be familiar to you from the existing Foundry datasets. So that means that when data is marked upstream as, say, having PII, the markings propagate downstream as you transform and work with your data, and that will flow all the way into the ontology. Incremental tracking on the platform allows for CDC-style readers to keep track of exactly where they're at so that they don't fall behind and they never miss a row. Managed maintenance. We've made this super easy on the platform. When we talk about the advantages that we get when we have compaction, we need to do a bit more effort in order to actually allow folks to do that compaction operation very easily and with just a few clicks. As Ted mentioned before, bringing your own bucket and your own keys is critical to what we're trying to achieve with the Iceberg catalog. So that means if you have an existing AWS S3 or Blob Storage in general, our catalog will work with that out-of-the-box. And of course, I wouldn't be here if I couldn't say that the ontology can natively be backed by these new Iceberg tables, allowing for very efficient syncs and faster performance as we head towards our objects.

[07:03] **Zander:** Ted, should we show them what it looks like in reality?

[07:06] **Ted:** I think we should.

### [07:06-11:04] Demo: Iceberg tables, maintenance, time travel and compare
[07:18] **Ted:** Here I have some data from my e-commerce side gig, and for those of you who've used the platform before, this is a very familiar view. It looks very much like the datasets that we have in the platform today. One thing you'll notice though is that this is an Iceberg table, and I want to highlight a couple of the features in the platform that we get from this. Firstly, Zander already mentioned maintenance. These are the procedures that keep your tables healthy and keep downstream reads performant. We've made this process very easy. I can add a maintenance task with just a few clicks. You can see that a few of the core procedures provided by open-source Iceberg are there for me to select, and I can also define a completely custom maintenance task. In this case, I'm going to choose "Rewrite data files", which is just what Iceberg calls compaction. There's a bunch of additional configurations I can choose, but for now we'll stick with the defaults. Once this is set up, it will run on our managed infrastructure and you don't need to worry about it.

[08:27] **Ted:** Another cool feature which Iceberg has is the ability to time travel over your data. This can be incredibly helpful in understanding how your data has changed, and it's allowed us to build this really useful interface to explore that. In this case, I want to see what's changed over the last few builds, so I can select a time range, specify a primary key, which I happen to know exists in this table, and then choose the time range that I'm interested in. Oh, okay. So, I actually see something a bit surprising here. A lot of rows have been removed from my table, and scrolling through it a bit, we see a pattern emerging. All of them have an order total of 100. Given this isn't something I necessarily expect, I think it's worth diving into a bit deeper and understand why this change has actually come about. And for that, we have the Compare tab. This is a really powerful tool that allows you to do high-level and semantic comparisons between any two tables. In this case, I actually just want to compare the table to a different version of the same table, so I'll select that. And then I'll pin to the version which I had in my time travel query. Once again, we see the same pattern emerging here, where previously I had 150,000 rows, and now I have just 133,000. Thankfully, this comparison tool makes my life easy and flags that there's actually been a code change between these versions. Clicking on that, I get this perfect attribution, where someone changed the code to have a filter condition that was greater than or equal to 100 and is now greater than 100. From this point, I can of course decide whether that change was correct or erroneous and remediate it.

[10:30] **Ted:** One of the reasons that I was particularly excited to show off this tooling, both time travel and comparison, is that, increasingly, these pipelines are being written and managed by agents. It's incredibly important to be able to understand how your data has changed, and perhaps more importantly, why. That's exactly what these tools do, so you can build agentically, but maintain confidence over your system and debuggability. Thank you.

### [11:04-12:41] Compute and logic layer requirements
[11:04] **Ted:** So, that covers data. What's required for sovereignty in the compute and logic layer? Firstly, you need to have the freedom to choose any language or tool. Secondly, and in a similar way to the data side, that logic needs to be portable. Thirdly, you should have the flexibility to choose the runtime and execution model that suits your use case. And finally, it should be possible to run all of this on whatever hardware you want. Once again, very happy to say that Foundry ticks all the boxes, [transcript incomplete; text between 11:36 and 11:58 missing]

[11:58] **Ted:** On portability, if you're staying in the platform, we have managed conversions that allow you to take the same logic definition layer and apply it across different execution backends. In the pro-code space, we also support open dialects that can be used against open-source technologies or even other platforms. On the runtime and execution optionality, we always allow you to pick the compute that suits your use case best, whether that's Spark, DataFusion, Polars, or Flink. And finally, on the hardware flexibility, we allow you to do CPU or GPU-based compute, and that can be in the cloud or on-premises.

### [12:41-15:36] Pipeline Builder and DataFusion/Spark conversion demo
[12:41] **Zander:** It's worth taking a moment to talk about what happens when you invest in some of the fundamentals that we provide you on the platform, like Pipeline Builder. For a very long time, we've allowed folks to define pipelines that actually execute against Spark. But they would execute against Spark at all scales. In recent history, we've invested an awful lot of time and effort into DataFusion, which is a single-node compute engine written in Rust. And we found the performance to be absolutely staggering. What we're able to provide for folks is a one-click experience to transform their pipelines from Spark into DataFusion with as little friction as possible. What that means is that folks are able to get the benefits that we provide by investing in the underlying infrastructure without users having to take on the operational burden of having to rewrite their code. And I think now, Ted's going to show us what that looks like.

[13:39] **Zander:** So, somewhere, Ted's been working on a SQL query here, and he's trying to figure out the sum of total orders every day. He's been able to iterate very quickly in this sort of SQL notebook environment. But actually he wants to turn this into a durable pipeline now that he can run on a schedule, maybe every day. And so, in one click he can click Export to Pipeline Builder. He can go and select a location for that pipeline to live. And then, hopefully what he'll show you in a brief second is that the logic has been transposed from the SQL dialect directly into the language that Pipeline Builder understands. And he's able to replicate that query with exact semantic match at zero cost. So you can see here that his query's been translated into Pipeline Builder. And now he can go ahead and add an Iceberg target. And he can do things like configuring data expectations to make sure that the data health that's coming through the pipeline on a daily basis matches exactly what his expectations are. He can go ahead and save and deploy that pipeline. And he can do that very, very quickly.

[14:47] **Zander:** But now imagine Ted's been running this pipeline for a few months, and the data scale has grown. And maybe DataFusion is no longer the appropriate choice of engine to use. With a single click, he goes in, he presses Convert, and he now has a Spark equivalent of the same pipeline, guaranteeing exactly the same semantics that he would have had before, but in the Spark world. He's able to then go and do all of the things that you used to be able to do, like configure native acceleration and advanced profiles, save and deploy that pipeline, along with all of the other benefits that you get from a production pipelining tool, like being able to unmark outputs [?], being able to branch and protect main, and all of the other things like unit testing that have made Builder a great tool for building production pipelines.

[15:36] **Zander:** Awesome.

### [15:36-17:22] Pipeline Agents
[15:41] **Zander:** Of course, one challenge we have is that not all logic or data definitions are in such a structured format as SQL or Pipeline Builder. And this makes it significantly more difficult to manage migrations. And for that, we actually have a really exciting new product to help, which is Pipeline Agents. In these cases, we can deploy agents against something less structured like Python code in order to fulfill these tasks. The example that we have up on the slide right now is an agent that was able to convert a PySpark transform into a Polars transform. And for those of you who haven't heard of Polars before, it's a single-node execution engine that is generally far more performant at small-to-medium data scale and generally also more cost-effective. One thing that I really want to highlight with this though is that the agent did a deterministic validation of the results. In this process, we're actually putting it on rails to ensure that by merging this pull request, you are not going to change any downstream data and potentially cause problems in production use cases. This conversion agent is just the first one which we're planning to roll out to people's code repositories, but we have ambitions to build many more. With this unlimited cognition, it's become possible to do granular optimizations on a code repo by code repo basis, and also deal with things like build failures in a more proactive way. In all of these cases, we will build rails to make sure that the checks are deterministic and to help the reviewer build confidence in the changes that the agent has made.

### [17:22-19:02] Operational burden: adjudication and managed profiles
[17:22] **Zander:** Now, I hope through the presentation thus far we've convinced you that Foundry gives you a lot of opportunities to choose in our very powerful and varied data stack. There is a concern with having so much varied and powerful options in the platform, though, which is that it can become operationally expensive to manage. We mitigate this by taking that operational burden away from you. One key way in which we do this is in how we manage runtime upgrades in production. When you deploy a pipeline in Foundry, it's constantly receiving updates to make sure that it's running on the latest and greatest technology. This in itself sounds scary, but we use a process called adjudication to make sure it's safe. When we get a new runtime version, we'll run it on your job, and in the case it fails, it will fall back to the last successful version. This means you never see a failed upgrade, and crucially, it means that we can do things like ship Spark 4, which is rolling out to the fleet as we speak, without users having to lift a finger. It's through this same process that we're able to continuously ship security fixes. Considering the ways in which AI has meaningfully changed the cybersecurity landscape, it's more important than ever to make sure that your alpha remains protected, and this is what helps us help you. Finally, we offer managed profiles, which will rightsize the compute allocated to your jobs based on recent historical runs. This ensures that you only end up paying for the compute that you actually use.

### [19:02-20:40] Serverless Python Transforms
[19:02] **Ted:** I have a very exciting, slightly more forward-looking investment in the infrastructure, which is Serverless Python Transforms. This is something that we hope to get to users by the end of the year. The backstory here is that historically, Python transforms have had significant overhead associated with them. This is because they need to run in a completely isolated setting, and because we have to deal with expensive, large Python environments to run them. The effect of this is that for a single-node transform in the platform today, even if it's completely trivial, we're looking at a run time of around 22 seconds, and a large portion of that is just waiting for resources and container initialization. The speedup on the new serverless infrastructure is over an order of magnitude. The same job can now run in just 0.66 seconds, and I understand that the question may be how, and the answer is years of engineering work. [laughter] But I think it speaks for itself in the result, and we're incredibly excited to see what people can do with this new, incredibly fast primitive in the platform.

[20:16] **Ted:** The thing I really want to highlight here though, and maybe echoing some of the points that Zander made earlier about Pipeline Builder, is that by investing in Palantir primitives and infrastructure, people are going to be getting this improvement for free. And so choosing to work within the platform means that you not only get security and stability, but continuous improvement.

### [20:40-21:15] Closing
[20:40] **Ted:** So, to round everything out and bring it together, Foundry gives you sovereignty in your data, and compute, and logic layers. This is important. It protects your alpha, and it gives you control over the decisions that matter to your organization. It also gives you the flexibility and freedom to make the trade-offs required. While you do that, focusing on the things which are actually important, we take on the burden of keeping it secure, maintainable, and stable. Thank you very much.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Sovereignty model | Seven layers, data at the bottom, knowledge at the top | 00:17 |
| Iceberg catalog status | Generally available | 02:10, 03:29 |
| Iceberg catalog interfaces | Open source REST specification and Arrow Flight SQL | 03:00 |
| Demo table row count change | 150,000 rows to 133,000 rows | 09:49 |
| Cause in demo | Filter changed from >= 100 to > 100 | 10:09 |
| Supported compute engines | Spark, DataFusion, Polars, Flink | 12:18 |
| DataFusion | Single-node compute engine written in Rust | 12:58 |
| Spark 4 | Rolling out to the fleet | 18:17 |
| Serverless Python Transforms (trivial single-node job) | About 22 seconds today vs 0.66 seconds; target availability end of the year | 19:12, 19:56 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:00 | Zander / Xander | Zander | medium | Ted introduces Zander; spelling varies within the file and sibling file 04 |
| 02:35 | virtual tables | Virtual Tables | high | Canonical product name |
| 07:48 | Speaker 1 | Ted | high | Same demo continues from Ted |
| 11:04 | Speaker 1 / Speaker 2 | Ted (11:04-11:58), Zander (12:41-19:02) | medium | Ted hands to Zander at 12:41 and says Ted will demo; labels unified from context |
| 19:02 | Speaker 2 | Ted | low | Speaker refers to points Zander made earlier, implying a speaker change; exact switch point unclear |
| 14:47 | unmark outputs | unmark outputs [?] | low | Possibly "mark" or "protect"; kept raw |
| 11:36 | Foundry ticks all the boxes, (cut off) | transcript incomplete marker | high | Raw gap between 11:36 and 11:58 |
| 20:16 | Xander | Zander | medium | Spelling unification |
