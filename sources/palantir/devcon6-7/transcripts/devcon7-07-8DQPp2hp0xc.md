# Data Sovereignty with Multi-Modal Data Plane | DevCon 7

- **Event**: `devcon7` (#7)
- **URL**: https://www.youtube.com/watch?v=8DQPp2hp0xc
- **Duration**: `21:15` (`1275`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=6`, `input_tokens=120987`, `output_tokens=6489`)

---

Here is the verbatim transcript of the video segment provided:

[00:00] Ted: Hello, everyone. Thank you so much for joining us today. My name's Ted, and I lead the data plane along with my colleague here, Zander.  
[00:09] Ted: And today, we're going to talk to you about data sovereignty in Foundry with the multimodal data plane.  
[00:17] Ted: So, Palantir models sovereignty in seven layers, with data at the bottom, and the knowledge that your organization ultimately runs on at the top.  
[00:26] Ted: I think the most important question to answer off the bat is, why does any of this matter?  
[00:32] Ted: Well, sovereignty means ownership over the value that your organization creates.  
[00:38] Ted: It's alpha.  
[00:40] Ted: If the data, logic, and decisions that power that alpha are locked into an external system, then so is your advantage.  
[00:48] Ted: Each and every one of these layers is an opportunity for you to retain control or to lose it.  
[00:55] Ted: Today, we're going to very specifically focus on the data and compute and logic layers.  
[01:02] Ted: These are foundational in the stack.  
[01:04] Ted: Everything above them depends on them.  
[01:08] Ted: You cannot be sovereign over your models or your ontology if you aren't sovereign over your data or your compute and logic.  
[01:16] Ted: For each of these layers, we're going to dive into what sovereignty requires,  
[01:20] Ted: how Foundry fulfills that,  
[01:21] Ted: and then we have a couple of specific examples to show you.  
[01:26] Ted: So, let's start with data.  
[01:28] Ted: What does it actually take to be sovereign over your data?  
[01:33] Ted: First, it needs to be stored in open table formats.  
[01:38] Ted: Proprietary formats that only a single vendor can read are no good.  
[01:42] Ted: As an extension to that, the data itself needs to be portable.  
[01:46] Ted: It should be easy to move it elsewhere should you require to.  
[01:51] Ted: You should be able to query existing data in place  
[01:55] Ted: without having to do expensive copies.  
[01:59] Ted: And finally, the data should be accessible to any tool through standard interfaces.  
[02:06] Ted: I'm pleased to say that Foundry ticks all of the boxes.  
[02:10] Ted: Um on the open table front, we recently made our Iceberg catalog generally available.  
[02:16] Ted: For those of you who maybe haven't heard of Iceberg before, it's an open table specification that's supported by most query engines and most data platforms.  
[02:26] Ted: On the portability, we allow you to store those tables in your own buckets, and you can even choose to encrypt them with your own keys.  
[02:35] Ted: On querying existing data in place, we have virtual tables.  
[02:40] Ted: These allow you to store pointers to data in Databricks, Snowflake, BigQuery, or cloud storage,  
[02:48] Ted: um and and not have to make duplicates of that data in Foundry at all.  
[02:53] Ted: This means that Foundry and MMDP can fit very seamlessly into existing data estates.  
[03:00] Ted: Finally, on the standard interfaces front, our Iceberg catalog follows the open source REST specification, and on top of that, we also support Arrow Flight SQL.  
[03:13] Ted: So across those four categories, Iceberg came up in three of them.  
[03:18] Ted: And I think it's worth doing a bit of a deeper dive on what makes Iceberg so critical to data sovereignty.  
[03:26] Zander: Thanks, Ted.  
[03:29] Zander: So, I'm super excited to be able to say that the Iceberg catalog is now GA, and it's available to all of our users.  
[03:35] Zander: But what is Iceberg, and why do we care about it?  
[03:39] Zander: Apache Iceberg is an open table format that decouples the query engine from the underlying data.  
[03:47] Zander: What that means is that you can bring your own engines, like Spark or Trino, Flink or DuckDB, or external systems, like Snowflake or Databricks, and query the same data with the same governance and underlying semantics.
[03:50] **Zander:** Flink or DuckDB or external systems like Snowflake or Databricks and query the same data with the same governance and underlying semantics.  
[04:02] **Zander:** Iceberg also gives us a whole host of additional benefits that are worth talking about for a moment.  
[04:08] **Zander:** Compaction of your data allows for granular control over the size of your Parquet files, allowing for true petabyte-scale tables.  
[04:17] **Zander:** Row-level updates and deletes allow for novel new pipelining capabilities like CDC-style pipelines.  
[04:26] **Zander:** Metadata parsing allows for very efficient queries and scans making OLAP-style queries incredibly performant on the platform, especially when you're using SQL Studio.  
[04:37] **Zander:** And ex- uh exotic partitioning schemes allow you to he- allow users to have very granular control over the underlying layout of their data, again, improving performance.  
[04:49] **Zander:** But this is the tip of the iceberg.  
[04:54] **Zander:** What we've learned as we've started to build out our catalog is that the specification lacks a lot of things that our users deserve in terms of the ergonomics of using these tables on the platform.  
[05:05] **Zander:** Examples of those include transactional builds and not leaving uh tables in an undefined state just because they fail or run out of memory.  
[05:15] **Zander:** Schemas per branch. The Iceberg specification doesn't natively allow us to mutate schema on a branch. That means adding columns, changing their types, or removing columns is something that is currently purely blocked as a an activity that you can do on main.  
[05:31] **Zander:** We've allowed the catalog to keep track of what a schema looks like on a branch, allowing you to really experiment with your data, figure out what you want it to look like in terms of the schema and the underlying files, and then merge your logic and data together.  
[05:47] **Zander:** We've brought governance that should be familiar to you from the existing Foundry data sets. So that means that when data is marked upstream as say having P- PII, the markings propagate downstream as you transform and work with your data, and that will flow all the way into the ontology.  
[06:04] **Zander:** Incremental tracking on the platform allows for CDC-style readers to keep track of exactly where they're at so that they don't fall behind and they never miss a row.  
[06:15] **Zander:** Managed maintenance. We've made this super easy on the platform. So when we talk about the the advantages that we get when we have compaction, we need to do a bit more effort in order to actually allow folks to to to do that compaction operation very easily and with just a few clicks.  
[06:33] **Zander:** As Ted mentioned before, bringing your own bucket and your own keys is critical to to what we're trying to achieve with the Iceberg catalog. So that means if you're have an existing AWS S3 or or Blob Storage in general, our catalog will work with that out-of-the-box.  
[06:49] **Zander:** And of course, I wouldn't be here if I couldn't say that the ontology can natively be backed by these new Iceberg tables allowing for very efficient syncs and faster performance as we head towards our objects.  
[07:03] **Zander:** Ted,  
[07:04] **Zander:** should we show them what it looks like in reality?  
[07:06] **Ted:** I think we should.  
[07:18] **Ted:** So here, uh I have some data from my e-commerce side gig, and for those of you who've used the platform before, this is a very familiar view. It looks very much like uh the data sets that we have in the platform today.  
[07:34] **Ted:** One thing you'll notice though is that this is an Iceberg table, and I want to highlight a couple of the features in the platform that we get from this.  
[07:44] **Ted:** Firstly, Zander already mentioned maintenance. These are the procedures that keep your tables healthy and
[07:48] **Speaker 1:** These are the procedures that keep your tables healthy and keep downstream reads performant.

[07:53] **Speaker 1:** We've made this process very easy. I can add a maintenance task with just a few clicks.

[07:58] **Speaker 1:** You can see that a few of the core procedures provided by open-source Iceberg are there for me to select, and I can also define a completely custom maintenance task.

[08:08] **Speaker 1:** In this case, I'm going to choose "Rewrite data files", which is just what Iceberg calls compaction.

[08:14] **Speaker 1:** There's a bunch of additional configurations I can choose, but for now we'll stick with the defaults.

[08:21] **Speaker 1:** Once this is set up, it will run on our managed infrastructure and you don't need to worry about it.

[08:27] **Speaker 1:** Another cool feature which Iceberg has is the ability to time travel over your data.

[08:33] **Speaker 1:** This can be incredibly helpful in understanding how your data has changed, and it's allowed us to build this really useful interface to explore that.

[08:43] **Speaker 1:** In this case, I want to see what's changed over the last few builds, so I can select a time range,

[08:49] **Speaker 1:** uh spec a primary key, which I happen to know exists in this table,

[08:54] **Speaker 1:** and then choose the time range that I'm interested in.

[08:59] **Speaker 1:** Oh, okay. So, I actually see something a bit surprising here. Uh a lot of rows have been removed from my table, and

[09:07] **Speaker 1:** scrolling through it a bit, we see a pattern emerging.

[09:12] **Speaker 1:** All of them have an order total of 100.

[09:16] **Speaker 1:** Um, given this isn't something I necessarily expect,

[09:19] **Speaker 1:** I think it's worth diving into a bit deeper and understand why this change has actually come about.

[09:25] **Speaker 1:** And for that, we have the Compare tab.

[09:28] **Speaker 1:** This is a really powerful tool that allows you to do high-level and semantic comparisons between any two tables.

[09:35] **Speaker 1:** In this case, I actually just want to compare the table to a different version of the same table, so I'll select that.

[09:44] **Speaker 1:** And then I'll pin to the version which I had in my time travel query.

[09:49] **Speaker 1:** Once again, we see the same pattern emerging here, where previously I had 150,000 rows,

[09:57] **Speaker 1:** and now I have just 133,000.

[10:02] **Speaker 1:** Thankfully, this comparison tool makes my life easy and flags that there's actually been a code change between these versions.

[10:09] **Speaker 1:** Clicking on that, I get this perfect attribution, where someone changed the code to have a filter condition that was greater than or equal to 100 and is now greater than 100.

[10:23] **Speaker 1:** From this point, I can of course decide whether that change was correct or erroneous and remediate it.

[10:30] **Speaker 1:** One of the reasons that I was actually particularly excited to show off this tooling, both time travel and comparison, is that, increasingly, these pipelines are being written and managed by agents.

[10:41] **Speaker 1:** It's incredibly important to be able to understand how your data has changed, and perhaps more importantly, why.

[10:48] **Speaker 1:** And that's exi- exactly what these tools do, so you can build agentically, but maintain confidence over your system and debuggability.

[11:00] **Speaker 1:** Thank you.

[11:04] **Speaker 1:** So, that covers data.

[11:06] **Speaker 1:** What's required for sovereignty in the compute and logic layer?

[11:11] **Speaker 1:** Firstly, you need to have the freedom to choose any language or tool.

[11:16] **Speaker 1:** Secondly, and in a similar way to uh the data side, that logic needs to be portable.

[11:22] **Speaker 1:** Thirdly, you should have the flexibility to choose the runtime and execution model that suits your use case.

[11:30] **Speaker 1:** And finally, it should be possible to run all of this on whatever hardware you want.

[11:36] **Speaker 1:** Once again, very happy to say that Foundry ticks all the boxes,
[11:58] **Speaker 1:** On portability, if you're staying in the platform, we have managed conversions that allow you to take the same logic definition layer and apply it across different execution backends.

[12:09] **Speaker 1:** In the pro-code space, we also support open dialects that can be used against open-source technologies or even other platforms.

[12:18] **Speaker 1:** On the runtime and execution optionality, we always allow you to pick the compute that suits your use case best, whether that's Spark, DataFusion, Polars, or Flink.

[12:29] **Speaker 1:** And finally, on the hardware flexibility, we allow you to do CPU or GPU-based compute, and that can be in the cloud or on-premises.

[12:41] **Speaker 2:** And it's worth taking a moment to talk about what happens when you invest in some of the fundamentals that we provide you on the platform, like Pipeline Builder.

[12:49] **Speaker 2:** So for a very long time, we've allowed folks to define pipelines that actually execute against Spark. But they would execute against Spark at all scales.

[12:58] **Speaker 2:** And in recent history, we've invested an awful lot of time and effort into DataFusion, which is a single-node compute engine written in Rust. And we found the performance to be absolutely staggering.

[13:08] **Speaker 2:** And what we're able to provide for folks is a one-click experience to in order to actually transform their pipelines from Spark into DataFusion with as little friction as possible.

[13:19] **Speaker 2:** What that means is that folks are able to get the the benefits that we provide by investing in the underlying infrastructure without users having to take on that operational burden of having to rewrite their code.

[13:30] **Speaker 2:** And I think now, Ted's going to show us what that looks like.

[13:39] **Speaker 2:** So, somewhere,

[13:41] **Speaker 2:** Ted's been working on a a SQL query here, uh and he's trying to figure out the the sum of total orders every day. Uh and he's been able to iterate very quickly in this sort of SQL notebook environment. But actually he wants to turn this into a durable pipeline now that he can run on a schedule, uh maybe every day. And so, in one click he can click Export to Pipeline Builder.

[14:03] **Speaker 2:** He can go and select a location for that pipeline to live. And then, hopefully what he'll show you in a brief second is that the logic has been transposed from the SQL dialect directly into the language that Pipeline Builder understands. And he's able to replicate that query uh with exact semantic match uh at zero cost.

[14:22] **Speaker 2:** So you can see here that his query's been translated into Pipeline Builder. And now he can go ahead and add an Iceberg target. Uh and he can do things like configuring data expectations to make sure that the the data health that's coming through the pipeline on a daily basis matches exactly what his expectations are.

[14:41] **Speaker 2:** He can go ahead and save and deploy that pipeline. And he can do that very, very quickly.

[14:47] **Speaker 2:** But now imagine Ted's been running this pipeline for a few months, and the data scale has grown. And maybe DataFusion is no longer the appropriate choice of engine to use.

[14:57] **Speaker 2:** With a single click, he goes in, he presses Convert,

[15:01] **Speaker 2:** and he now has a Spark equivalent of the same pipeline, guaranteeing exactly the same semantics that he would have had before, but in the Spark world.

[15:11] **Speaker 2:** He's able to then go and do all of the things that you used to be able to do, like configure things like native acceleration and advanced profiles, save and deploy that pipeline,

[15:20] **Speaker 2:** along with all of the other benefits that you get from a production pipelining tool, like being able to unmark outputs, being able to branch and protect main, uh and and all of the
[15:29] **Speaker 1:** and and all of the other things like unit testing that have made Builder a great tool for building production pipelines.

[15:36] **Speaker 2:** Awesome.

[15:41] **Speaker 2:** Uh of course, one challenge we have is that not all logic or or data definitions are in such a structured format as SQL or Pipeline Builder. 
[15:51] **Speaker 2:** And this makes it significantly more difficult to manage migrations. 
[15:55] **Speaker 2:** And for that, we actually have a really exciting new product to help, 
[15:59] **Speaker 2:** which is Pipeline Agents. 
[16:02] **Speaker 2:** So in these cases, we can deploy agents against something less structured like Python code in order to fulfill these tasks. 
[16:09] **Speaker 2:** The example that we have up on the slide right now is an agent that was able to convert a PySpark transform into a Polars transform. 
[16:18] **Speaker 2:** And for those of you who haven't heard of Polars before, it's a single-node execution engine that is generally far more performant in the small-to-medium data scale and generally also more cost-effective. 
[16:30] **Speaker 2:** One thing that I really want to highlight with this though, is that the agent did a deterministic validation of the results. 
[16:38] **Speaker 2:** In this process, we're actually putting it on rails to ensure that by merging this pull request, you are not going to change any downstream data and potentially cause problems in production use cases. 
[16:51] **Speaker 2:** Now this conversion agent is just the first one which we're planning to roll out to people's code repositories, but we have ambitions to build many more. 
[16:58] **Speaker 2:** With this unlimited cognition, it's become possible to do granular optimizations on a code repo by code repo basis, and also deal with things like build failures in a more proactive way. 
[17:10] **Speaker 2:** In all of these cases, we will build rails to make sure that the checks are deterministic and to help the reviewer build confidence in the changes that the agent has made. 

[17:22] **Speaker 2:** Now, I hope through the presentation thus far we've convinced you that Foundry gives you a lot of opportunities to choose in our very powerful and varied data stack. 
[17:33] **Speaker 2:** There is a concern with having so much varied and powerful options in the platform, though, which is that it can become operationally expensive to manage. 
[17:42] **Speaker 2:** We mitigate this by taking that operational burden away from you. 
[17:48] **Speaker 2:** One key way in which we do this is in how we manage runtime upgrades in production. 
[17:53] **Speaker 2:** When you deploy a pipeline in Foundry, it's constantly receiving updates to make sure that it's running on the latest and greatest technology. 
[18:02] **Speaker 2:** This in itself sounds scary, but we use a process called adjudication to make sure it's safe. 
[18:09] **Speaker 2:** So when we get a new runtime version, we'll run it on your job, and in the case it fails, it will fall back to the last successful version. 
[18:17] **Speaker 2:** This means you never see a failed upgrade, and crucially, it means that we can do things like ship Spark 4, which is rolling out to the fleet as we speak, without users having to lift a finger. 
[18:29] **Speaker 2:** It's through this same process that we're able to continuously ship security fixes. 
[18:35] **Speaker 2:** Considering the ways in which AI has meaningfully changed the cybersecurity landscape, it's more important than ever to make sure that your alpha remains protected, and this is what helps us help you. 
[18:47] **Speaker 2:** Finally, we offer managed profiles, which will rightsize the compute allocated to your jobs based on recent historical runs. 
[18:56] **Speaker 2:** This ensures that you only end up paying for the compute that you actually use. 

[19:02] **Speaker 2:** I have a very exciting, slightly more forward-looking investment in the infrastructure, which is Serverless Python Transforms. 
[19:12] **Speaker 2:** This is something that we start to hope to get to users by the end of the year. 
[19:16] **Speaker 2:** Uh and the backstory here is that historically, Python transforms
[19:21] significant overhead associated with them.  
[19:24] This is because they need to run in a completely isolated setting, and because we have to deal with expensive,  
[19:30] large Python environments to run them.  
[19:33] The effect of this is that for a single node transform  
[19:37] in the platform today,  
[19:39] uh, even if it's completely trivial,  
[19:41] we're looking at a run time of around 22 seconds,  
[19:44] and a large portion of that is just waiting for resources and container initialization.  
[19:50] The speedup on the new serverless infrastructure is  
[19:54] over an order of magnitude.  
[19:56] The same job can now run in just 0.66 seconds,  
[20:00] and I understand that the question may be how,  
[20:03] the answer is years of engineering work.  
[20:06] [laughter] Um,  
[20:07] but I think it speaks for itself in the result, and we're incredibly excited  
[20:11] uh to see what people can do with this new, incredibly fast primitive in the platform.  
[20:16] The thing I really want to highlight here though, and maybe echoing some of the points that Xander made earlier about Pipeline Builder,  
[20:23] is that by investing in Palantir primitives and infrastructure,  
[20:26] people are going to be getting this improvement for free.  
[20:30] Uh, and so choosing to work within the platform means that you not only get security and stability,  
[20:36] but continuous improvement.  
[20:40] So, to round everything out and bring it together,  
[20:44] Foundry gives you sovereignty in your data, and compute, and logic layers.  
[20:49] This is important. It protects your alpha,  
[20:52] and it gives you control over the decisions that matter to your organization.  
[20:57] It also gives you the flexibility and freedom to make the trade-offs required.  
[21:03] While you do that, focusing on the things which are actually important,  
[21:07] we take on the burden of keeping it secure,  
[21:09] maintainable,  
[21:10] and stable.  
[21:13] Thank you very much.
