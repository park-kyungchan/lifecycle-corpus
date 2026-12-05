---
event: devcon4
index: 3
video_id: 7QzrPRM8Bqw
title: "Deep Dive: Optimizing Data Pipelines with Iceberg Tables and Lightweight Compute | DevCon 4"
url: https://www.youtube.com/watch?v=7QzrPRM8Bqw
duration: 21:02
session_type: deep-dive
speakers:
  - name: Ted Chester Jenks
    role: group engineering lead in the data plane group in Foundry
  - name: Matthew Bayer
    role: developer on the compute engines team
  - name: Unknown speaker 1
products: [Foundry, Iceberg, Virtual Tables, Pipeline Builder, Contour]
organizations: [Palantir, BigQuery, Snowflake, Databricks, AWS, Azure, GCP]
summary: Ted Chester Jenks and Matthew Bayer present two Foundry data platform features, Iceberg tables and lightweight transforms. Iceberg brings an open table and catalog specification, compaction, row-level edits, branching and schema evolution to Foundry datasets, with a petabyte production case where file count dropped and a failing 2-hour pipeline became fast. Lightweight transforms run single-node engines (Polars, DuckDB, pandas, DataFusion, Arrow) in Python transforms and Pipeline Builder, with an internal pipeline going from a day and a half of compute on Spark to under two hours on Polars. They also show LLM-assisted Spark to Polars migration.
keywords: [iceberg, apache iceberg, lightweight transforms, polars, duckdb, datafusion, spark, compaction, virtual tables, pipeline builder, python transforms, single-node compute, llm migration, branching]
source: palantir/raw/talks/devcon4/devcon4-03-7QzrPRM8Bqw.md
corrections: 28
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Deep Dive: Optimizing Data Pipelines with Iceberg Tables and Lightweight Compute | DevCon 4

## TL;DR
- Foundry is migrating native datasets to Apache Iceberg; the feature is in beta and being tested on a few stacks.
- Early benchmarking showed around a 30% performance improvement on the TPC-DS benchmark with Iceberg.
- Iceberg unlocks in-place row-wise edits and deletions while keeping downstream incrementality, plus table compaction of many small files into fewer larger files.
- In a production case with a dataset over a petabyte, automatic compaction cut the file count and a downstream pipeline that previously ran out of memory after 2 hours was able to complete after migration.
- Lightweight transforms provision a single node and support Polars, DuckDB, pandas, Arrow and others; they are GA [?] and the default for Python transforms, and in beta for Pipeline Builder.
- An internal job-events pipeline (5 billion input rows, 240 million output rows) went from an aggregate compute runtime of a day and a half on Spark to under two hours on Polars.
- An LLM can sometimes one-shot Spark to Polars pipeline translation, and more often get it 90% of the way.

## Outline
1. [00:04-01:51] Introductions and the data platform
2. [01:51-03:29] What Apache Iceberg is
3. [03:29-05:37] Why Iceberg matters in Foundry
4. [05:37-08:15] Foundry's Iceberg implementation and beta access
5. [08:15-10:29] Production case: a petabyte dataset migrated to Iceberg
6. [10:29-11:46] Virtual tables and flexible compute
7. [11:46-13:31] Federated compute and modern single-node engines
8. [13:31-15:26] Lightweight transforms and IDE support
9. [15:26-16:31] Availability: Python transforms and Pipeline Builder
10. [16:31-18:04] Building a lightweight Python transform
11. [18:04-19:08] Adoption and where the gains come from
12. [19:08-20:49] Internal pipeline optimization and LLM-assisted migration
13. [20:49-21:02] Closing

## Transcript
### [00:04-01:51] Introductions and the data platform

[00:04] **Unknown speaker 1:** Please welcome from Palantir Ted Chester Jensen and Matthew Bayer.

[00:04] **Ted Chester Jenks:** Thank you everyone for joining us. We're going to talk to you a bit today about how you can optimize data pipelines in Foundry with some of the newer features that we've been working on. Specifically, we're going to take a look at Iceberg tables and lightweight transforms. Before we get into that, I'm Ted. I'm a group engineering lead in our data plane group in Foundry.

[00:39] **Matthew Bayer:** And I'm Matthew, a developer on our compute engines team.

[00:39] **Ted Chester Jenks:** So, we can break our data platform down into three main columns of features. At the center, we have our orchestration and governance features. These are things which historically Foundry has been incredibly strong at. So you'll be familiar with a lot of the sort of scheduling functionality that we have, the data lineage through which you can view your enterprise pipelines, and of course we take security very, very [?]. In addition to these features we have storage and compute, and a lot of the work that we've been doing recently has

[01:18] **Ted Chester Jenks:** focused around making these as flexible, modern and modular as possible. So on top of the things which a lot of you will have experience with using, our core dataset, stream and media set primitives as well as our compute with Flink and Spark, we've opened up new modalities in both of these spaces to make things more [?]. The first thing I want to touch on is Iceberg tables. The big headline news here is that we're migrating native Foundry datasets to use Iceberg. This is a feature that's currently in beta.

### [01:51-03:29] What Apache Iceberg is

[01:51] **Ted Chester Jenks:** We have it testing on a few stacks right now. And so to get going, let's talk a bit about what Iceberg actually is. So Apache Iceberg is an open-source project. And at its core, it defines a table specification. A table specification is a metadata layer that lives just above your data file format. So in your data file format, which is typically Parquet, you have your tabular data stored. We care about a lot of information in addition to that.

[02:25] **Ted Chester Jenks:** Things like schema, branches and transactions all fall into what we call the table specification. Traditionally these things have been managed with a proprietary system in Foundry. The innovation of Iceberg is to do it in a standardized and open way. This makes your data completely portable and interoperable between different platforms and compute engines.

[02:49] **Ted Chester Jenks:** In addition to this table spec, and really critical to the success of Iceberg, is the catalog specification that's also specified within the framework. A catalog is a server that can serve information about your tables, crucially where they're located. And in Iceberg, there's simply a REST API that you can implement. And as long as you're compliant with this, then all of the Iceberg clients will be able to read your data. For us, this is a place where we can plug in all of our proprietary concepts. So things like Foundry governance, things like Foundry metadata, and of course, all of the sort of version control is managed in this [?]. The final thing that we get from Iceberg

### [03:29-05:37] Why Iceberg matters in Foundry

[03:29] **Ted Chester Jenks:** is the clients. So, Iceberg provides a bunch of open-source clients in different languages and compute engines which can be used to easily read your data. Some of the ones you may have heard of are PyIceberg, which allows you to read Iceberg tables from Python, as well as the connectors that exist for engines such as Spark and DuckDB. So, that's an overview of what Iceberg actually is. I suppose the next question is why should you care? Well, we get a few key benefits from introducing Iceberg in Foundry.

[04:04] **Ted Chester Jenks:** First and foremost, there are huge performance upsides. Early benchmarking showed around a 30% performance improvement on the industry-standard TPC-DS benchmark thanks to the advanced partitioning schemes that Iceberg uses as well as its metadata [?]. In addition, it unlocks features which previously did not exist in the [?]. Namely, it unlocks in-place row-wise edits and deletions while maintaining downstream incrementality.

[04:36] **Ted Chester Jenks:** This is something that wasn't previously possible due to the way that metadata was stored in Foundry tables, and it meant that in order to perform these kinds of workflows, which are typical in things like CDC, you had to re-snapshot your entire dataset. Another feature that's unlocked with Iceberg is table compaction. So this is the rewriting of many small data files into fewer, larger files. It's an optimization that improves the performance of downstream reads as it reduces the IO overhead incurred in reading the dataset. Finally, and as I already alluded to on the last slide, it

[05:13] **Ted Chester Jenks:** gives us great interoperability. This is true both for external reads, so if you're reading from another platform or maybe in a local session, but it's also true within the platform. It makes it much, much easier for us to pick up the latest and greatest tech when it comes to different compute engines or different frameworks, as connectors exist in the open-source community and don't have to be built from scratch every time.

### [05:37-08:15] Foundry's Iceberg implementation and beta access

[05:37] **Ted Chester Jenks:** We've done a bunch of work to make our implementation of Iceberg best-in-class. So the central column that you see on the slide here refers to some of those features that we're particularly proud of. Our branching implementation goes above and beyond what exists in the open-source community and essentially gives you the full feature set that you'll be used to with Foundry datasets today. This is a very mature and Git-like version control system.

[06:03] **Ted Chester Jenks:** We've implemented schema evolution that allows incremental transforms to change the shape of data over time without having to replace or re-snapshot your data. We've expanded the concept of transactionality that exists in Iceberg and made it more robust, reducing the amount of conflicts you get from parallel writes on the same dataset, which ultimately saves compute, as our testing showed that these conflicts meant you got a lot of failed jobs and a lot of rerun compute. And finally, we've worked with the open-source community to get double encryption included in the spec. The implementation for this is still

[06:41] **Ted Chester Jenks:** being built out in the open source. But the headline is that on top of the encryption which you get from your cloud provider, keys can be stored locally and encrypted client-side, reducing the single point of failure in the case that a cloud provider gets compromised. On top of these table features, all of the existing data platform features that you'll be used to in Foundry will continue to work on Iceberg datasets.

[07:07] **Ted Chester Jenks:** So things like code provenance, being able to jump into the code repo that your dataset came from, data lineage, being able to view your full enterprise pipelining, version level security [?], and then maintenance tasks like retention will continue to work. So based on that last slide, I'm sure all of you are desperate to get your hands on this and will be eager to find out how that's possible. As I said, we're in beta and the answer is to come and chat with me. I'll be here for the next two days. I can give you my email. There's some eligibility requirements at this point, but we can have that discussion. I'd be

[07:46] **Ted Chester Jenks:** particularly interested in hearing from you if you fall into one of the following four categories. So if you've got really large-scale data where you're hitting performance issues, if you have datasets that have lots of small files and that's causing downstream reads to be expensive, if you have use cases that would benefit from row-level edits or deletions, or if you have use cases that would benefit from interoperability. So maybe you want to read data externally in another platform or locally, then please reach out.

### [08:15-10:29] Production case: a petabyte dataset migrated to Iceberg

[08:15] **Ted Chester Jenks:** So that's the sales pitch over. I want to show you now what we were able to achieve in production by deploying Iceberg in Foundry. In this particular case, we had a single dataset that was over a petabyte in size. So pretty big. It was made up of millions of files and it was continually growing. This was an ingest of data from an external source and it was building every few minutes or so. The result is that the file size optimization was very, very poor. There were loads of small files and downstream reads were incredibly expensive.

[08:50] **Ted Chester Jenks:** In addition, there were cases where in-place row-level edits or deletions were needed due to erroneous data, but this simply wasn't possible. The only way to achieve this would have been to re-snapshot the entire dataset. So to rewrite a petabyte of data, and that was simply prohibitively expensive. A final point is that interactive analysis in apps like Contour was getting pretty slow, as you can imagine.

[09:15] **Ted Chester Jenks:** So the solution, of course, it won't surprise you, was to migrate this entire pipeline over to use Iceberg tables. The first and probably most important thing that this gave us was the ability to run automatic compaction. You can see that we reduced the file count by [?]. And the performance implications of this were drastic. The Slack message here is a testimonial from a downstream consumer who had a pipeline that was taking 2 hours, and after that two hours the build simply ran out of memory and failed.

[09:51] **Ted Chester Jenks:** After the migration they were able to execute the same pipeline in just 2 [?]. This is also thanks to things like the metadata management that Iceberg uses. So some of those performance characteristics I alluded to earlier. And on top of these performance benefits, we were able to now do row-level edits and deletions in place. So that workflow that was simply blocked before became possible, and downstream, interactive analysis in apps like Contour was way, way easier, and this became a much more productive workflow for all the analysts who relied on this [?]. So that about summarizes what I wanted

### [10:29-11:46] Virtual tables and flexible compute

[10:29] **Ted Chester Jenks:** to talk about with Iceberg tables, and that speaks to what we're doing in the platform with our native data storage to improve interoperability and to modernize the platform. I want to just quickly point to the fact that we're doing things beyond this. So in many cases you may have existing data that's stored outside of Foundry, in other platforms, maybe BigQuery or Snowflake or Databricks. For these we have Virtual Tables. So this allows you to read data from external sources and to use Foundry as if it's a native dataset. We basically want this experience to feel completely, completely analogous to if your data lived within the platform. With that I'm going to pass over to Matt who's going to talk to you a bit about

[11:07] **Matthew Bayer:** Great. Thanks Ted. So as Ted had discussed on the left side of the slide, we've made a number of interoperability investments in flexible storage. So this means storing data in traditional Foundry datasets, as Iceberg tables, and even outside the platform. We have parallel investments for flexible compute. So whereas traditionally you may have experience writing Spark pipelines within the platform, we have a number of different options that we're actively investing in as time goes on. So I want to touch on the fact that we have federated compute, which allows you to push compute down to

### [11:46-13:31] Federated compute and modern single-node engines

[11:46] **Matthew Bayer:** other platforms like BigQuery, Snowflake or Databricks. But today we're going to focus on lightweight transforms, which is our in-platform offering for flexible compute. You can see there we have a couple of different runtimes under lightweight: Polars, pandas and DuckDB. We're going to chat about those as a way to provide more flexibility into the runtimes and query engines you're using in your transforms in platform. So just to back up before we talk about what lightweight transforms are, I want to highlight why it's important now. So one key thing we've seen in the open-source community is that the compute ecosystem is changing. Whereas beforehand many pipelines of many different scales would have to be handled in a distributed framework like Spark, we've seen an

[12:24] **Matthew Bayer:** explosion in the number of highly efficient modern query engines on the market today. So I have three of them up on the slide here. We have Polars, DuckDB, and Apache DataFusion. These are all highly performant modern single-node compute engines that are blowing away benchmarks. So I've also copied over some of the key features that they like to advertise on why you should use their query engines. I want to highlight that there's a couple of similarities. So first they're all written in native languages. For Polars and DataFusion that's going to be Rust and for DuckDB that's going to be C++.

[12:55] **Matthew Bayer:** This is important because it allows your pipelines to fully leverage the hardware at hand, whether it's something like parallel vectorized execution or more efficient memory management. The second feature that all these runtimes highlight is an efficient streaming engine, which means you don't have to load your whole dataset into memory. This allows you to run very, sorry, lightweight profiles against very large datasets, often operating on datasets that are much larger than memory, since you never have to hold the whole thing at the same time. So how do we leverage these modern, highly performant single-node compute engines within Foundry? That's where lightweight transforms come in. So what are

### [13:31-15:26] Lightweight transforms and IDE support

[13:31] **Matthew Bayer:** lightweight transforms? It's a simple way to provision single-node compute within the platform for pipelines of small to medium size. So I want to highlight some of the key things we've seen here as we've experimented with them internally and out in the field. Again, we've seen that lightweight pipelines can be highly scalable and performant, mainly owing to the query engines they're running under the hood. We have first-class APIs for Polars, DuckDB, pandas, Arrow, and a few others that are growing all the time. And we've seen these scale to pretty large data scales. So you can reliably process tens of gigabytes and for some pipeline

[14:08] **Matthew Bayer:** shapes even go into the hundreds of gigabytes and terabyte scale on a single node. You're going to get full feature coverage for lightweight transforms as you would with traditional Spark transforms within the platform. So things like incremental, handling media, handling external connections. We're at par between single-node lightweight and your traditional Spark. You're going to see efficient memory usage in a multi-engine scenario. So what that means is you can bring in whatever compute runtime you'd like, as a Python package or as your own container that you'd like to run in a single node, and leverage the streaming compute and native engines that we were chatting about before. You're going to see that you're able to process data of

[14:47] **Matthew Bayer:** unprecedented scale with a very low resource profile. And finally, I want to touch on the fact that we have modern IDE support as folks navigate either writing pipelines in a new framework that they haven't seen before or migrating old pipelines to a new framework for the efficiency gains. So what do you get here? Well, we have a modern VS Code environment. You can run it either within the platform or locally and push up to your code repository. And this also comes with the Continue extension, which is an LLM assistant that has access not only to the documentation about transforms but documentation about the framework you're using, which is going to help you both migrate and author pipelines as well as optimize them if you have a better

### [15:26-16:31] Availability: Python transforms and Pipeline Builder

[15:26] **Matthew Bayer:** rewrite that you could do. So where are we at with lightweight transforms today? Well, we have two separate lightweight offerings within the platform. If you're familiar with Python transforms and Pipeline Builder, we have them both. So for Python transforms, this is GA [?] and in fact the default within the platform. So you can see we're calling @transform.using within the Python decorator. What that does under the hood is you start writing a lightweight transform and you're going to have a single node provisioned to you. It's totally configurable. So you can request an exact amount of memory and compute for the transform you want to run. And you're off. We also have an offering for Pipeline Builder in beta. This is pretty neat because it's a low-code scenario. So we can translate your Pipeline Builder pipeline to run in Spark or on lightweight.

[16:06] **Matthew Bayer:** It's dead simple. We have a dropdown and you just have to click convert to lightweight pipeline. What this is going to do is move you off of Spark and move you to a single node running DataFusion. So we're going to chat about a couple of use cases we've seen with lightweight and some of the gains we've had. Actually, we're going to go in a slightly different order. We're going to build a lightweight Python transform together.

### [16:31-18:04] Building a lightweight Python transform

[16:31] **Matthew Bayer:** This is going to be notional. I really want to just highlight how flexible this environment is, especially if you come from an environment where you're tied down to just writing Spark or just writing some framework. We're going to go through with an example input and just build up a slightly overly complex but very flexible pipeline here. So you can see at the top we're defining a transform. We're just specifying an input and an output and putting that @transform.using decorator on top to define a lightweight Python transform.

[16:59] **Matthew Bayer:** Next, it turns out this table is actually an Iceberg table, as Ted had been discussing before. So, we're going to read it in as Iceberg and scan it out. We can then pull in pandas if we choose, if it's advantageous to the scenario, convert our Iceberg table to pandas, and perform some computation on it. Maybe we're a fan of DuckDB. Well, we can read it in as DuckDB and query it. Maybe we're a fan of Polars. We can read in that dataset within Polars and perform native Polars computation on it. And really I want to highlight the decision of the runtime is pushed to the user. So if you have a shape of pipeline that's optimized for some specific query engine you can bring it in, or if you're

[17:37] **Matthew Bayer:** familiar with authoring in a framework you can bring that in as well. So finally we're going to take our Polars data frame, convert it to Arrow and write it back to Iceberg. So now no production pipeline would be written like this with four or five different runtimes. But I just want to highlight that you can do whatever you want and again you can bring in arbitrary Python packages if you want to process in your own way and even bring your own images if you don't want to run Python at all. So we've seen tremendous adoption of lightweight transforms in the field.

### [18:04-19:08] Adoption and where the gains come from

[18:04] **Matthew Bayer:** We've been using it internally and some of our internal managed pipelines as well as working with customers to migrate legacy, expensive Spark pipelines to lightweight. I just have highlighted some testimonials from customers and internal devs alike. And we've been seeing some results that are a little bit too good to be true. We've seen a number of pipelines that are both faster and more resource efficient. So the gains come from a bunch of places. First, we've seen a bunch of places where these runtimes are just faster than Spark. The second thing is in a single-node compute scenario, you're dropping the overhead of running distributed compute. So you're no longer serializing data between nodes or waiting for executors to spin up. And

[18:42] **Matthew Bayer:** you get the advantages there. When you combine this with the fact that over time hardware is getting cheaper, memory in particular is getting cheaper, and you're allowed to provision much larger single nodes within compute providers like AWS, Azure or GCP, this opens up a whole new world where you can process ultra-large datasets within lightweight transforms, within a single node, and run within these highly efficient native frameworks.

### [19:08-20:49] Internal pipeline optimization and LLM-assisted migration

[19:08] **Matthew Bayer:** So I want to zoom in on one internal pipeline that we optimized. So we have a dataset internally at Palantir which handles events about jobs. So for a number of jobs around the fleet we just record, like, did jobs fail, when did they run, and the such. So we often query that in cases like bug fixing and performance analysis, and we used to do that with Spark. So this dataset is around, it's on the scale of tens of terabytes, but for the particular query we're interested in, it's again 5 billion rows of input and 240 million rows of output. We can see on the bottom we used to run this with Spark, the aggregate compute runtime was a day and a half. So

[19:46] **Matthew Bayer:** this is quite expensive and quite slow. We recently migrated this pipeline to Polars and we can see the total compute usage went down to under two hours. So it's both faster and cheaper. I want to zoom in a bit on LLM translation here. So a lot of folks, when dealing with lightweight transforms or new frameworks, are concerned about either the education costs of getting upskilled in a new framework or migration costs. What I have here is a multi-hundred-line Spark transform. On the left I've just said convert this to Polars please. Under the hood the agent is smart enough to say, hey, Polars can be run in lightweight. So let's convert

[20:23] **Matthew Bayer:** this Spark pipeline to lightweight, and then it goes off. So, we've seen a number of cases where an LLM can completely one-shot pipeline translations and the only human input is in review. And we've seen an even larger number of cases where it can get you 90% of the way. So, it can keep you up to date with the Polars API or whatever runtime you want to use, and then just have the human finish the last bit. So, it's been a tremendous efficiency improvement as well.

### [20:49-21:02] Closing

[20:49] **Matthew Bayer:** That's all I have for lightweight. Unless you have anything else, Ted, I'm super excited to share these features with you and even more excited to see what you build.

[20:49] **Ted Chester Jenks:** Yeah, with that I think we have some time to take any questions you all [?]

## Key facts
| Fact | Value | Time |
|---|---|---|
| Iceberg in Foundry status | Beta, testing on a few stacks | 01:18 |
| TPC-DS improvement with Iceberg | Around 30% | 04:04 |
| Production dataset size | Over a petabyte, millions of files, built every few minutes | 08:15 |
| Downstream pipeline before migration | Took 2 hours, then ran out of memory and failed | 09:15 |
| Beta access | Eligibility requirements; four categories of interest (large-scale data, small files, row-level edits, interoperability) | 07:46 |
| Lightweight transforms scale | Tens of gigabytes reliably, some pipelines into hundreds of gigabytes and terabyte scale on a single node | 13:31 |
| Lightweight Python transforms status | GA [?] and the default | 15:26 |
| Lightweight in Pipeline Builder | Beta; convert to lightweight pipeline moves from Spark to a single node running DataFusion | 15:26 |
| Internal job-events pipeline input and output | 5 billion rows in, 240 million rows out | 19:08 |
| Spark aggregate compute runtime | A day and a half | 19:08 |
| Polars aggregate compute usage | Under two hours | 19:46 |
| LLM-assisted migration | One-shot translation in some cases; 90% of the way in more cases | 20:23 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:04 | Palunteer | Palantir | high | Company name misrecognized; context is the speakers' employer |
| 00:04 | Ted Chester Jensen | Ted Chester Jenks (in speaker label) | medium | Video description spells the name Jenks; the talk only has the ASR spelling |
| 01:18, 07:46 | (dropped words after "more", "very very", "this", "metadata", "in the", "relied on this") | [?] markers | low | Words missing from the caption text at chunk boundaries; position marked, nothing added |
| 02:49, 04:04, 07:07 | (gaps and unclear words) | [?] markers | low | Same as above; "version level security" kept as heard and marked [?] |
| 01:51 | paret | Parquet | high | Typical data file format under Iceberg |
| 03:29 | PI iceberg | PyIceberg | high | Iceberg client for Python |
| 03:29, 11:46, 12:24, 16:59 | Duct DB / ductb / DuctTb / duct db / duct | DuckDB | high | Single-node engine named alongside Polars and DataFusion |
| 04:04 | TPCDS | TPC-DS | high | Standard benchmark name |
| 04:36, 06:03, 08:50 | renapshot | re-snapshot | high | Context: rewriting the whole dataset |
| 07:46, 08:50, 09:51 | rowle | row-level | high | Row-level edits and deletions |
| 07:07 | code provenence | code provenance | high | Foundry feature |
| 08:15, 08:50 | pabyte | petabyte | high | Dataset size |
| 09:15 | (missing number after "reduced the file count by") | by [?] | low | Number not captured in the caption text |
| 09:51 | (missing unit after "just 2") | just 2 [?] | low | Unit not captured; earlier text says 2 hours before |
| 10:29 | data bricks | Databricks | high | External platform name |
| 10:29 | virtual tables | Virtual Tables | high | Canonical Foundry feature name |
| 11:46, 12:24, 17:37, 19:46, 20:23 | Polers / polars / pullers | Polars | high | Single-node engine (Rust) |
| 12:24, 16:06 | Apache Data Fusion / data fusion | Apache DataFusion / DataFusion | high | Rust query engine |
| 13:31 | arrow (after ">>" marker) | Arrow | high | Arrow API; the ">>" is a caption artifact |
| 14:47 | continue extension | Continue extension | medium | Name of the LLM assistant extension |
| 15:26 | this is G | this is GA [?] | low | "G" probably generally available; not certain |
| 15:26, 16:31 | at transform.using | @transform.using | high | Python decorator spoken aloud |
| 15:26, 16:06 | pipeline builder | Pipeline Builder | high | Canonical product name |
| 18:04 | executives | executors | high | Spark executors spin up; context is distributed compute overhead |
| 19:08 | Palunteer | Palantir | high | Company name misrecognized |
| 19:46 | multiundline | multi-hundred-line | medium | Garbled compound; best reading from context |
| 19:46, 20:23 | LM | LLM | high | Acronym for large language model |
| 20:49 | (trailing "questions you all") | questions you all [?] | low | Caption ends mid-sentence |
