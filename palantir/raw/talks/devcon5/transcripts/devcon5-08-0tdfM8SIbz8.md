# Deep Dive: Interoperability at Scale with the Multimodal Data Plane | DevCon 5

- **Event**: `devcon5` (#8)
- **URL**: https://www.youtube.com/watch?v=0tdfM8SIbz8
- **Duration**: `18:13` (`1093`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=5`, `input_tokens=103514`, `output_tokens=6037`)

---

All spoken words from the video clip are provided below as a transcript, with associated timestamps and speaker tags:

- **00:04** Speaker: Hello, everyone. Thank you very much for coming. Today, I'm going to talk to you about the latest and greatest in the multi-modal data plane. But before I explain what that is, I'll quickly introduce myself.
- **00:16** Speaker: So, I'm Ted. I co-lead our data plane group. Broadly speaking, we look after all of the core data platform features within Foundry.
- **00:27** Speaker: So, a lot of you are probably going to be thinking, off the bat,
- **00:33** Speaker: what is a multi-modal data plane?
- **00:36** Speaker: It's our open data and compute architecture that allows you to integrate, manage, and ultimately extract value from your data.
- **00:43** Speaker: It supports structured data, unstructured data, media, time series, and streams.
- **00:49** Speaker: And at the crux of it all, we want to provide this without requiring you to do lengthy migrations or expensive replatforming efforts. Everything should just work seamlessly.
- **01:01** Speaker: In a single phrase, it's the foundation of our AI platform.
- **01:07** Speaker: So, in a more concrete terms, let me give you an overview of some of the products that fall into MMDP.
- **01:15** Speaker: You can broadly break the data platform down into three pillars.
- **01:20** Speaker: In the core, we have features that run across the entirety of Foundry and AIP.
- **01:25** Speaker: These are based around orchestration and governance.
- **01:29** Speaker: They provide functionalities like data lineage,
- **01:32** Speaker: our enterprise pipeline management tooling,
- **01:35** Speaker: and, of course, our best-in-class security model.
- **01:38** Speaker: They're absolutely core to the development of MMDP. And whether we're building interoperability with external platforms or extending the feature set of our internal data platform,
- **01:49** Speaker: these are always critical, and we never compromise.
- **01:53** Speaker: On the left, you can see we have storage. And the theme here is interoperability.
- **01:59** Speaker: Whether data is stored externally, or whether it's stored within the platform,
- **02:04** Speaker: all of our products should work seamlessly,
- **02:06** Speaker: and there should be no
- **02:08** Speaker: there should be no gaps.
- **02:10** Speaker: The
- **02:12** Speaker: the most popular product, which really encompasses this to date, is virtual tables,
- **02:16** Speaker: which allow you to store references to externally stored data sets. These could be in platforms like Databricks, BigQuery, or Snowflake.
- **02:24** Speaker: All of our analytics, pipeline, and ingestion into ontology features work seamlessly with these as if they were natively hosted data sets.
- **02:33** Speaker: A more nascent project is our undertaking of providing native Iceberg tables.
- **02:39** Speaker: The key motivator for this was to unlock the interoperability features that Iceberg brings brings as an open standard.
- **02:46** Speaker: But on top of this, we get a bunch of extra really cool features in the platform
- **02:50** Speaker: and some pretty nice performance upgrades, too.
- **02:54** Speaker: So, these two interoperability plays are on top of our core multimodal data architecture,
- **03:00** Speaker: which we get from media sets, streams, and data sets,
- **03:04** Speaker: all of which can power multimodal models in the platform.
- **03:08** Speaker: Finally, on the right here, I have our compute pillar. And the theme here is flexibility.
- **03:15** Speaker: In the platform, we allow you to choose the most appropriate compute for the job.
- **03:19** Speaker: So, for real-time processing, you can use Flink on top of streams.
- **03:24** Speaker: For low-latency, hyper-efficient batch transformations, you can use our single-node compute engine offerings.
- **03:30** Speaker: And then, for really big data, you can utilize Spark.
- **03:34** Speaker: On top of these in-platform offerings, we allow you to push down compute to external systems through our federated compute.
- **03:42** Speaker: A more recent area of investment has been SQL.
- **03:46** Speaker: We undertook this as a way of exposing Foundry compute in a way that was more familiar to more users, helping make the the whole platform more accessible.
- **03:55** Speaker: Today, I'm going to do a real deep dive on two of these:
- **03:59** Speaker: federated compute,
[03:50] **Speaker:** earlier, to more users, helping make the the whole platform more accessible.  
[03:56] Today, I'm going to do a real deep dive on two of these: Federated Compute and SQL.  
[04:02] We're going to start with SQL.  
[04:05] Our investments in this space run really deep in the platform,  
[04:09] but the primary thing that you're going to notice will probably be the new SQL console.  
[04:14] It looks like a pretty standard SQL editor, and it's very lightweight and minimal.  
[04:19] It allows you to run queries on both datasets and ontologies.  
[04:23] It allows you to create and update tables,  
[04:26] and it allows you to save these analyses in worksheets in your Compass file tree.  
[04:33] So the question that you might ask off the bat is,  
[04:36] why do we care so much about investing in SQL?  
[04:39] Well, SQL truly is the lingua franca of data.  
[04:44] By allowing users to work with ontologies and datasets with SQL,  
[04:48] we fully democratize access.  
[04:51] There's no Palantir syntax, no special jargon,  
[04:55] no uh custom tool chains required.  
[04:58] I can't count the number of times where I've been on site with a customer,  
[05:02] or I've spoken to a guardian at previous DevCons,  
[05:04] and they've told me that an org of data scientists and data engineers have an entirely SQL-based tool chain,  
[05:11] and when they have to migrate to Foundry, this causes friction.  
[05:16] These are the kind of barriers that we're looking to remove and allow you to extract as much value as possible from AIP.  
[05:23] Another major benefit of SQL is that it's fast by design.  
[05:28] Its simplicity allows editors to stay lightweight and snappy,  
[05:32] and it allows engines to perform uh very, very well.  
[05:36] To fully leverage this, we've actually built out two new query engines: one for datasets and one for ontologies.  
[05:42] So in the dataset case, we have Furnace,  
[05:45] and this decouples the SQL query syntax from the underlying execution engine.  
[05:50] This has two main benefits: The first is that we can use heuristics to route to the most appropriate compute possible,  
[05:57] but it also means that we can pick up on the latest and greatest in query engine technology  
[06:01] without breaking user queries.  
[06:05] The final and perhaps the most exciting uh benefit of adopting SQL  
[06:10] is that it's perfectly suited to an agentic world.  
[06:14] LLMs have long proved that they're really good at writing SQL queries.  
[06:18] This will come as no surprise to anyone who's used AIFDE or the Foundry MCP server,  
[06:23] as a SQL tool gets used incredibly extensively in both.  
[06:28] As we invest in the actual behaviors that we support through SQL,  
[06:32] we're unlocking more functionality in a syntax that is very well supported by these models.  
[06:39] So, a SQL editor.  
[06:42] It's not particularly revolutionary, right?  
[06:45] Well, that's right,  
[06:46] and this is why I said our SQL investments run deep.  
[06:51] The SQL console is just an interface,  
[06:54] but it's not the reason you should be getting excited about SQL in Foundry and AIP.  
[06:59] This is a reflection on what we've known here at Palantir for a long time,  
[07:02] which is that a SQL editor on its own is a useful tool,  
[07:06] but it doesn't provide value in production workflows.  
[07:10] What you should instead be excited by is the integrations that we're building out.  
[07:15] So yes, you can analyze ontologies and you can analyze datasets,  
[07:20] but more importantly, you can power agents.  
[07:23] As I already said, it's used extensively by AIFDE and in- and Foundry MCP today,  
[07:27] and as we add more and more functionalities, it's going to allow agents  
[07:31] to interact with the platform in an idiomatic way.  
[07:35] We allow you to transform data in place for the first time in Foundry,  
[07:39] which unlocks new rapid prototyping flows.  
[07:43] And finally, we shipped SQL functions, which allow you to define functions on top of your ontology in SQL,  
[07:49] providing a new and
[07:54] I have a short demo that runs you through the suite of features.  
[07:59] Um, so, as you would expect, we're able to run some queries here,  
[08:02] which look at data sets in our platform.  
[08:05] We can load up a worksheet that has some saved analysis and run through these queries.  
[08:11] As I said, these worksheets are compass resources, so they can be shared between you and your colleagues.  
[08:16] We can then take advantage of an all-new feature,  
[08:19] the ability to run a CREATE TABLE statement  
[08:21] and materialize the results of a query.  
[08:24] This was never possible in an interactive interface like this before.  
[08:28] But you'll see that, under the hood, it still just runs a build, meaning it's fully integrated with our orchestration and governance.  
[08:34] And things like data lineage work exactly as you would expect.  
[08:38] In the video, I go on to take an object type,  
[08:41] uh sorry, build an object type off of the table that I just created.  
[08:44] The reason I'm doing this is so I can show off some of the ontology SQL functionalities,  
[08:48] but I've sped it up here for convenience.  
[08:51] I wanted to keep the whole video, uh, without any breaks, though,  
[08:55] um, just so I could show you how easy it is to go from  
[08:58] analyzing datasets,  
[08:59] transforming your data into the shape to ingest into ontology,  
[09:03] bringing it through to the ontology,  
[09:05] and then going on into the app-building, AI, and, and, ultimately, value creation layer of the platform.  
[09:12] So, you can see, from Ontology Manager, we have the same SQL Console interface,  
[09:16] only this time, we have ontology resources in our Explorer.  
[09:20] I can, once again, run interactive queries on top of this.  
[09:23] You can see here that I do a basic filter just to get a single row from the object type.  
[09:29] And then, when I'm happy with my analysis, I can save it in a worksheet.  
[09:34] There's actually two states of the worksheets.  
[09:36] There's a draft state, which is private and auto-saves and allows you to iterate on some analysis.  
[09:41] And then, when you're happy with it, you can save it as a fully-fledged file.  
[09:45] Once saved, we can publish a function.  
[09:47] And it literally takes one click, a few fields, and you're ready to go.  
[09:52] This function can then be used from workshops, actions, whatever you want.  
[09:57] I think that this is particularly exciting  
[09:59] as it's one of the fastest ways to get through to that app-building layer of the platform.  
[10:07] So, hopefully, based on what you've seen, you're excited.  
[10:10] But I want to tell you that we're far from done.  
[10:14] As I said, we want to make SQL a fundamental building block in the platform  
[10:19] that allows you to leverage the full AIP ecosystem.  
[10:23] As such, we have many more integrations to build.  
[10:28] Firstly, we want to build a Workshop integration to allow you to leverage SQL queries and SQL analysis from AIP applications.  
[10:35] We want to add support for SQL object sets so that you can maintain the semantic layer of the ontology  
[10:41] on top of the output of your queries.  
[10:44] We want to allow you to embed these analysis in reports  
[10:47] so that you can create artifacts that are more meaningful than the raw data alone.  
[10:51] We want to allow you to store procedures so that you can modularize pieces of logics  
[10:56] and, and reuse them in multiple places.  
[10:58] We want SQL enterprise pipelining capabilities  
[11:01] to allow you to take these analyses and scale them into something produ- for production workflows.  
[11:07] And, finally, we want integrations in our data catalog to give you a new way of exploring your data.  
[11:16] The next thing I wanted to talk about was federated compute.  
[11:21] I really like this diagram, as I think it's a good representation of how a lot of Palantirians think about AIP.  
[11:29] At the top layer, we have the ontology,  
[11:32] which forms the foundation of our value and decision-making layer.  
[11:37] That's what's powering agents, automations, and ap-
[11:41] Below that in the core, we have governance and orchestration,  
[11:45] and this is what allows you to deploy and to run these applications at scale.  
[11:50] And then in the foundation, we have the multi-modal data plane.  
[11:55] This layer exists to get your data into the ontology as quickly and as easily as possible.  
[12:03] We recognize that to do that, it may mean taking advantage of existing resources in your organization,  
[12:10] fitting seamlessly into what a data architecture you already have set up,  
[12:14] or just uh working around existing barriers that exist in messy real-world situations.  
[12:21] So to power the multi-modal data plane, we have both in-platform compute and federated compute.  
[12:28] A few years ago, our data platforming capabilities looked something like this:  
[12:33] You had a Foundry dataset input,  
[12:35] you could define a transformation on that, which would run in Spark, and you would output to another Foundry dataset.  
[12:43] Now Spark was a pretty reasonable choice here.  
[12:47] It can run arbitrary data scale. It'll work for a 1 MB table, and it will work for a 1 PB table.  
[12:53] However,  
[12:54] a jack of all trades is a master of none,  
[12:57] and the compute landscape has shifted significantly since Spark was originally developed.  
[13:04] In recognition of this fact, we invested heavily in compute optionality in the platform.  
[13:10] We added support for single-node compute engines like Polars, DuckDB, and DataFusion.  
[13:17] This was in response to the fact that we now run in a cloud native way,  
[13:21] instead of running on commodity hardware, where we need to share the load of compute between a bunch of machines together.  
[13:28] On top of that,  
[13:29] advancements in GPU and CPU architectures have meant that the parallel processing that we can leverage on a single machine has greatly improved.  
[13:38] As such, these single-node engines are able to deliver incredible performance and efficiency characteristics.  
[13:46] Seeing the adoption across the fleet since we initially rolled this out has been amazing,  
[13:50] and it's been particularly cool to see the latency-critical workflows that were previously not possible with batch compute,  
[13:56] but can now be delivered with these single-node engines.  
[14:00] Uh if you would like to hear like more detail about these offerings in particular,  
[14:04] we actually did a deep dive on this last DevCon, which you can find on YouTube.  
[14:10] We built on this flexibility that we established with the options to choose single-node compute uh compute engines,  
[14:17] and we extended the virtual table primitive that existed in the platform.  
[14:22] So, as I already mentioned, virtual tables allow you to essentially store references to externally stored data.  
[14:29] And in the platform, they look just like a regular dataset.  
[14:33] Well, what we then did is we allowed you to define a transform on that data, just as you would be able to do with any other dataset.  
[14:40] But what was special is that the compute would run in the external source system.  
[14:46] This shows our commitment to two things:  
[14:49] Firstly, it shows that you're able to leverage whatever compute makes most sense for your organization and use case.  
[14:57] And secondly, it shows the commitment to fit with existing data architectures.  
[15:02] There is one key problem with this architecture, though,  
[15:05] and it's that the data and the compute must be collocated and federated.  
[15:11] While, in some cases, this makes perfect sense,  
[15:14] it does have the downside that it it means you're tightly coupled to whatever external system you choose.  
[15:21] A more recent development is our deep integration with Snowflake,  
[15:26] allowing you to leverage Snowflake compute on top of
[15:29] on top of Foundry-defined transforms in the platform.  
[15:33] So, as you can see here, with a Foundry Iceberg input table  
[15:37] and a Foundry Iceberg output table,  
[15:39] you now have the choice of single-node compute,  
[15:42] Spark,  
[15:43] or Snowflake.  
[15:45] What's particularly special about this  
[15:47] is that you can continue to leverage  
[15:49] the orchestration, governance,  
[15:51] and pipeline authoring features of Foundry,  
[15:54] while leveraging Snowflake's compute.  
[15:56] For me, this is an incredibly energizing workflow to deliver on  
[16:01] as it really hits at the crux of what MMDP is trying to achieve.  
[16:05] That is a truly interoperable data plane  
[16:08] where there are no caveats, and it's low-friction,  
[16:11] and it's a real first-class offering.  
[16:15] I have a short video that shows you just how first-class this is.  
[16:18] So, from a table, you can go to create a Pipeline Builder pipeline  
[16:22] as you normally would.  
[16:24] And at the bottom, where you would normally select between Spark or single-node,  
[16:28] you can also select to choose external compute.  
[16:33] Here we set it up with an existing Snowflake connection.  
[16:36] And this connection just tells the pipeline where the compute should run.  
[16:41] From there, you get a completely normal pipeline authoring experience in Pipeline Builder.  
[16:46] And this, to me, is what is so special about this offering.  
[16:51] Pipeline Builder, in my opinion, is one of our most impressive applications.  
[16:55] It's so strongly typed. It's so feature-rich,  
[16:58] and there's really nothing else like it on the market.  
[17:01] To be able to take advantage of this  
[17:03] in your broader data architecture is a humongous win.  
[17:08] In this case, we're just defining a really simple pipeline that filters down to a single row.  
[17:13] And as you can see, all of the normal pipeline uh capabilities like preview  
[17:17] work exactly as they would with any other Pipeline Builder pipeline.  
[17:22] When we go ahead and run this, you'll be able to see that the compute is running in Snowflake,  
[17:27] and once that underlying query gets kicked off,  
[17:30] we actually get a nice button that can take us to the external platform  
[17:35] and actually show us where that compute ran.  
[17:45] So, just to round out discussion,  
[17:47] I wanted to frame how you should think about data plane in the broader context of AIP today.  
[17:53] Over the next two days, you're going to see a ton of really cool demos and products  
[17:58] that make use of AI and agentic flows.  
[18:03] But the success of all of these depends on your data,  
[18:06] your ability to scale, and your ability to build.  
[18:09] That is what we are here to deliver on.
