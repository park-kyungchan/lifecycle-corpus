# Deep Dive: Agentic Acceleration at Army Software Factory | DevCon 5

- **Event**: `devcon5` (#10)
- **URL**: https://www.youtube.com/watch?v=Osa9yw_IFgc
- **Duration**: `25:01` (`1501`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=7`, `input_tokens=142555`, `output_tokens=7321`)

---

Here is the complete verbatim transcript of the video segment, including timestamps and speaker labels:

[00:04] **Lieutenant Colonel Mark Escue:** Good afternoon. Uh, I am Lieutenant Colonel Mark Escue, and I'm joined here uh with my colleague, Mr. Alan Monahan. Uh, we are very proud to be here to talk to you about some of the work that the Army Software Factory has been doing in modernizing the Army's business practices through agentic automation uh, and using a lot of the tools and capabilities that you've all been learning about today. What we're going to talk to you about is a real Army problem that was submitted to us, that was worked on by one of our software development teams and pushed into deployment.

[00:40] First, I'd like to give you a brief introduction of what the Army Software Factory is. The Army Software Factory uh was stood up about five years ago as a pilot program to test out the capabilities of soldiers performing software operations. Software operations is delivering results through software delivery to solve real Army problems. This program has been incredibly successful within the Army. We've shown that active-duty soldiers can come in, identify problems, scope them, develop, and deliver real solutions. We work across a variety of different tech stacks to include uh some of the technologies you're going to see today to provide real mission value to the Army.

[01:21] What we try to do is uh at the Army Software Factory is is provide two things: we provide people trained in software operations and outcomes. The people that we produce are trained in product management, design, uh software development, and platform engineering. Those people work at the software factory to solve problems, and then go out into the force to go to various echelons and solve real-world mission problems at scale.

[01:50] The second thing I would like to talk about is the outcomes. You see some metrics behind me that outline some of the value that we have contributed to the Army. What we try to do is actually identify the right problem and identify how a software solution can be implemented to solve that problem and bring real mission value. We do this at the operational, tactical, and strategic level. Uh, a lot of the applications that you would think about with Army software are, you know, probably more tactically-oriented. What we're going to talk about today is some of the enterprise-level problems that we've identified, specifically one with implementing digital transformation, modernization of legacy systems. The The Army is a large enterprise. We have uh a lot of legacy processes, systems, IT applications that need to be modernized, need to be streamlined. Our software teams go out and tackle these problems and really deliver the value that our stakeholders need. So with this, I'm going to hand it over to Mr. Monahan, who is going to go through a live demo of what we've done with this problem.

[03:01] **Alan Monahan:** Thank you. So, as Mark said, our software teams develop software solutions for real Army problems. One of our teams is currently working on modernizing a process involving taking personnel, identifying uh training locations, identifying training paths, as well as optimizing uh the uh training cycles, the uh throughput for training organizations, and distribution of training so that long-term, we can fulfill the needs of personnel for the Army. So, the software team, developing a software solution that involves what is currently being done, which is the same process, but with legacy code uh written in SAS, rather complicated forecasting model to help with that forecasting. SAS is a statistical analysis language uh and it's run on on-premises servers in another organization with a
[03:50] complicated forecasting model to help with that forecasting. SAS is a statistical analysis language, and it's run on on-premises servers in another organization with a lot of manual overhead, a lot of manual work to actually run these forecast models, do those projections, and then adjust training down the road.  
[04:09] So our software team, as part of developing this solution, wasn't going to modernize that forecasting process, and they were able to do that. So a team of engineers, product management, and platform support,  
[04:22] using AIFDE, as well as some of the other AI coding tools within Foundry, started small with a single file of SAS.  
[04:30] Uh they were able to successfully convert it to a Foundry transform. With that success, they started to build up over the course of days larger and larger components of this forecasting model.  
[04:41] Additionally, they were able to build out a knowledge base in markdown so that future iterations of the AI agents can learn from what they've operated on in the past.  
[04:50] With the end goal, after about two weeks, was this entire forecasting model had been transformed into Foundry transforms and installed on our platform,  
[05:00] with some testing and validation ongoing as well. We've also taken the knowledge that we've learned, that knowledge base with markdown documents and all of our lessons,  
[05:10] transmitted that to the receiving organization so they can access and use these tools against other legacy code bases as well as continue to modernize and transform this current forecasting model. And then we can hook up our software solutions to that.  
[05:25] What we're doing now is looking to automate and build out agentic workflows to do a lot of automation that gets you from, uh gets you basically 90% of the way there very quickly so we can get to the last mile where the hard work and expertise is done. I'll show you that now.  
[05:44] So to start, we were talking about taking SAS code, transforming it into a set of Foundry transforms that can run on a modern cloud architecture.  
[05:54] We're going to go through five stages. One is decomposing those files, decomposing that code base into core components that we can then use later down the line.  
[06:03] Step two is once we've decomposed that, we look across the entire code base as well as individual files to identify different warnings, identify critical issues that need to be addressed prior to actually doing transforms.  
[06:15] After we've identified those issues and triaged them, we can go on to reconnaissance, which is a detailed exploration of each of the files as well as the code base and the processes around that.  
[06:25] All this information is used to go into two stages for the translation. One is decoding into pseudocode, and then taking that pseudocode and then encoding it into our target language.  
[06:36] So we do that for two reasons. One, that pseudocode is like a universal translation layer.  
[06:41] So for instance, if I want to transmit SAS and transform it into R, I just swap out the encoder for an R-specific encoder, and I don't have to worry about the rest of the pipeline. Everything up to that pseudocode point is still valid,  
[06:53] and then we can, you know, adjust encoding to different languages at rapid pace.  
[06:58] So now that we've gone through this, we'll go through each step in a little more detail.  
[07:03] Let's start with decoding. So a little bit about SAS, if you don't know it, I will pull up a little bit of SAS code here. This is all generated, so notional data.  
[07:12] But SAS is a procedural language, so it involves data steps where you process data, what's called proc steps or procedures where you do specific procedures,  
[07:20] and then macros, which is like building code at run time based on variables.  
[07:26] And you'll see some examples of this. This PROC SQL is actually how you run SQL in a SAS environment. You say PROC SQL, you run SQL statement.  
[07:34] Down here you'll see PROC MEANS, which is actually taking, in this case, the number of records, number of missing records, minimum and maximum of these columns, right? So you run a procedure, returns results, and then you move on, right?  
[07:46] Very, uh, listed out, and then files pass data to each other as
[07:52] So, our first step is to decompose this. Not just take a code file, but decompose it to core components that we can uh use down the line, as well as log that information for future use.

[08:04] So, in this case, in the middle is our code manifest, which is our entire codebase. We have six SAS files around it that make up this codebase. And then each SAS file is decomposed into the procedures it uses, the data sets it references, the data steps it uses, as well as macros, system functions, file inputs, and other information.

[08:23] So, out of one SAS file, we get nine different ontology objects of the core components of that file. And this is actually done just through regular expressions, all right? We have a pipeline that takes a SAS file, takes the text of it and parses it out to all these different components, and saves it to the ontology.

[08:39] That way we can build up a you know a knowledge base of procedures that are used and enrich that information to use it for future processes.

[08:49] In this this case, we have 54 different procedures identified, but only 12 unique ones. We can catalog that.

[08:56] So, after we've decomposed all the files, move on to the warning system.

[09:01] We take across the codebase uh across as well as each file and identify obvious warnings. They're either hard stops, which means this translation or transformation will not work without addressing, or soft flags, which is uh issues that we identified that may need to be addressed down the line, but aren't going to stop this process.

[09:17] This is our first human-in-the-loop interaction where we take a subject-matter expert address these hard-stop warnings, provide additional context and a way forward for the agents to use down the line.

[09:28] In this case, this is a uh essentially a warning agent which is takes all those core components, as well as the SAS file itself and does some triaging down.

[09:37] So, we load up all the objects um and all the data from that. And then we start running uh several logic functions: one to do dynamic warnings, one for circular dependencies, uh file references, if there's a local file that's referenced that we don't have, right? That would be a hard stop, and we need to identify where that file is.

[09:57] So, the outcome of this is a set of warning objects that need to be addressed by subject-matter experts or people who understand uh this codebase.

[10:05] Um you can see for this perspective like this, in this case, this is the first time I've run this. PROC GLM is a generalized linear model, and the agent really doesn't hasn't seen that before. It has no reference to what that is. We have SAS documentation we can add to understand that. Or a subject-matter expert can come in here, add notes to that to under to describe what that is, so agents down the line will know that that's a linear model, how that operates, and that sort of information. And we build up that corpus of knowledge, so future iterations will know what a uh PROC GLM is, a PROC REG, which is just another linear regression, and so on and so forth.

[10:40] And also identify maybe conditional statements that we need to to tweak and that sort of thing.

[10:45] Once we've addressed the warnings, we go back, and our Recon agent goes file by file and makes a comprehensive uh analysis of each file in human-readable form. So, this is the major the next major point where we bring in subject-matter expertise in the codebase to evaluate uh all this information coming in a human-readable form. We can add information to it and then approve this prior to our translation uh workflows.

[11:13] In this case, we get a summary of the file, what it's doing. We get a logical flow uh for each of the stages. I picked one file to follow all this through. This is our statistical forecast file that develops the forecast and builds it out.

[11:26] So, it breaks it down into stages, identifying what the inputs and outputs are, key operations, uh the workflow and logical flow of this file in a human-readable form, referencing data sets, referencing procedures, referencing variables that can input and output,
[11:30] **Speaker:** key operations,  
[11:31] uh  
[11:32] the workflow and logical flow of this file  
[11:34] in a human-readable form, referencing data sets, referencing procedures, referencing  
[11:39] variables in input and output.  
[11:41] For us to evaluate and re- and detail,  
[11:43] we have decision points, validation flags,  
[11:47] uh iterative steps,  
[11:49] and data that's necessary.  
[11:51] We also evaluate all the inputs,  
[11:53] so what external data sets are read in,  
[11:56] what temporary data sets are made,  
[11:59] upstream data sets, macro variables, everything that inputs into this and where it comes from as well across the code base.  
[12:05] We'll look at the output, so all the data sets that this file writes  
[12:09] and where that's used down the line as well as temporary and downstream usage,  
[12:13] uh global variables,  
[12:15] and the same. So comprehensive analysis of the inputs, the outputs.  
[12:18] We also look, since this is SAS, we do SAS specific inventories of those procedures I was talking about,  
[12:24] as well as macro analysis.  
[12:26] And finally, we summarize the risks.  
[12:29] So these are the risks that we saw before.  
[12:33] With some human intervention, this  
[12:35] regression that the agent uh did not know about,  
[12:38] uh we added some information and now it's recommending uh a Python library called statsmodels  
[12:43] that you can do linear regression on.  
[12:46] So, using some of the information we add, and this is added to the corpus of knowledge as well, so future iterations will understand that this Python library is probably referenceable  
[12:52] to this regression and does the same kind of work.  
[12:56] Then we triage it by high risks, medium risks,  
[12:58] and low risks. So this get you your comprehensive report on each file within that code base, as well as across the whole code base uh what you're looking at.  
[13:06] So after this approval,  
[13:08] uh after we prove all these reports,  
[13:10] then the automation kicks off to do two things. One, we're going to decode,  
[13:14] and then we're going to encode into our target language.  
[13:19] So we move on to the decode agent. So the decode agent  
[13:22] takes all of those recon reports.  
[13:25] We can see some of the information  
[13:27] that it pulls.  
[13:29] We take the SAS file, we take all the warnings from the manifest, we take the recon report from that file,  
[13:35] as well as some ancillary documentation  
[13:37] that we've ingested and made searchable  
[13:40] to evaluate and build up a kind of comprehensive  
[13:45] dossier  
[13:46] to pass into the pseudocode agent. So this is going to take all of this information,  
[13:52] file dependencies, warnings,  
[13:55] confirmed inputs and outputs,  
[13:58] and then develop  
[14:00] a pseudocode along a lot of translation rules  
[14:03] and staging or instances.  
[14:05] So the goal is not to just take a file and say straight pseudocode.  
[14:08] You'll see this is also going to break it down into execution stages. So not just a logical flow,  
[14:14] but what kind of  
[14:15] parts of the file can be grouped together in execution stages  
[14:18] that we can then triage later.  
[14:22] So, in this case, you know, we get an agent confidence score, how confident it is in the translation of this document.  
[14:27] Uh this recommended six identified six execution stages within this one file.  
[14:34] And you can see them here as a summary.  
[14:36] So we have historical data preparation,  
[14:38] we have model building infrastructure,  
[14:40] and then we have the actual statistical modeling.  
[14:44] Uh as well as some other information regarding uh encoding notes,  
[14:47] so some of the procedures being used, some of the warnings we identified earlier,  
[14:51] all  
[14:52] comprised in this uh what we call pseudocode document, which details these stages.  
[14:58] This is actually written out more for agents  
[15:00] as opposed to human-readable. So this is all JSON we're passing on down the line. JSON is works well with agents.  
[15:07] Um if you want to see the full, like raw pseudocode, in this case, Stage 1  
[15:10] has this logic, which is really pseudocode logic, step-wise what's going on and what's being referenced.  
[15:16] Stage 2 is also relatively short.  
[15:19] And you'll see Stage 3 is quite long and complex, right? So within those stages, we can identify complexity of how much work needs to be done as execution stages.
[15:20] **Speaker:** Stage three is quite long and complex, right?  
[15:23] So within those stages, we can identify a complexity of how much work needs to be done as that executes in stages.  
[15:31] So we've developed our decoding and our pseudocode documents.  
[15:34] It's time to move to the encoding pipeline, which takes this information and runs through the encoding.  
[15:40] There's actually a several-step process in an orchestrated manner.  
[15:44] So we start with the same pseudocode document that we were talking about.  
[15:48] That gets passed to an assessment agent.  
[15:50] So the assessment agent's job is to look at the complexity and the number of stages and how detailed those stages are, and identify if it's going to be a single agent or an orchestrated framework  
[16:01] to do these translations.  
[16:03] And if it is orchestrated,  
[16:05] uh what stages can be grouped together for a single agent to process, so that it keeps the context, as well as we can speed up the encoding within this.  
[16:13] And it gives it—we give it a framework across four different criteria regarding  
[16:20] how complex it is, and assign it a complexity score, and that determines if it's orchestrated and how many agents.  
[16:25] Going back to that concept of scoping agents down to limited context and limited work with that.  
[16:32] So in this case, we have four different dimensions: What's the number of outputs?  
[16:36] How much of the risk we identified earlier is concentrated in this file and in these stages, right?  
[16:42] As well as uh interdependencies and a general confidence, right? If we have a low confidence, that we're going to assign more agents to triage that and work on it.  
[16:51] After the assessment agent,  
[16:53] assessment agent generates an encoding session, which we save to the ontology.  
[16:57] So it just recommended an orchestrated framework, and it recommends three agents across those six stages we identified earlier.  
[17:05] And we also get a complexity assessment of why it made that decision and what the major signals were, so we can evaluate that later as well.  
[17:14] And you'll see here,  
[17:16] each of these of translation  
[17:18] agents is going to get various stages. This first one is getting stages one and two, which we identified were a little shorter.  
[17:24] Stage three is going to be translated by itself by an agent.  
[17:28] That was the long, complex forecasting model that was actually built out in that pseudocode.  
[17:32] And then four, five, and six are going to take a third agent.  
[17:34] So these can be done in parallel,  
[17:36] but are referenceable once we run the final Foundry transforms.  
[17:40] That gets passed to an orchestrator agent, which still develops what's called a transform contract for each of these stages here.  
[17:47] So a transform contract  
[17:49] tells the pseudocode what stages—  
[17:51] oh, tells the agent what pseudocode stages it's going to do.  
[17:53] We're going to pull all of that information in. We're going to pull in all the information from the reconnaissance report for that file, as well as the warnings associated with that file.  
[18:02] Uh we're going to pull in the lines of code from the SAS file that uh the pseudocode identified with those stages.  
[18:09] So we're not using all the file; we're just using the context that's relevant to that agent.  
[18:16] And then finally,  
[18:18] uh we're going to  
[18:19] develop what you see here, which is a transform contract.  
[18:22] So this is all the detailed information we had before, and instructions to spell out  
[18:27] this translation subagent how it's going to translate the file and the information it has.  
[18:32] So in this case, this uh once this transform contract is made, it triggers your subagent for each of these.  
[18:37] And we're going to go through several calls: one to filter information, one to validate  
[18:42] the lines of code that we pulled in versus uh what's referenced in the pseudocode document.  
[18:47] And then,  
[18:48] you know, all this information compiled together for the transform agent to actually pull the transform.  
[18:54] We're also pulling in Foundry documentation  
[18:56] that it can reference to understand how to write a transform, what that needs, and that sort of thing.  
[19:02] And then the final output,  
[19:04] after we operate all this,  
[19:06] is each of these subagents writes out a single Foundry transform.  
[19:10] So one SAS file has three individual Foundry transforms uh with the imports,  
[19:17] and key key indicator here and key op-
[19:53] **Allan Phillips**: Finally, to reference- to make it simple, we reference one SAS file to one Foundry transform in the end. We have a compilation agent which takes these transforms, compiles them together into one file, in operational order, deduplicates the imports, and does does validation across, to do validation of the code within these transforms as well as, uh, validation of the Python imports, um. And then this gets you to, uh, a set of transform files that should be rele- relevant against the SAS files. And that gets you to the last mile, right? Where the hard work begins and the expertise really helps of hooking those up to data sets, validating the outputs. And we're currently working towards, uh, building out validation and- and reference frameworks, so that we can start to evaluate the inputs and outputs of a file that we have, versus inputs and outputs of a transform, and any incongruencies, we're going to have agents start to validate and propose adjustments until those outputs are identical to each other.

[20:53] **Allan Phillips**: So, through this whole process, um, taking six files takes about an hour or so to process through all this, with some human intervention. Like I said, that gets you most of the way there. And then you can really spend your effort on that last mile to really, uh, hook everything up and validate.

[21:12] **Allan Phillips**: So what we've learned through this is a couple best practices I'd like to share. One is ontology as a data layer. Use the ontology to house, store and warehouse all of your knowledge from prior work, as well as passing that information on.

[21:26] **Allan Phillips**: Um, separation of concerns, right? So, one agent, scope it down to specific sets of work, so that we can focus and not have- provide too much context, which takes us to three: curate the context you're passing, so that we don't overload agents with too much information, and they start to get confused.

[21:42] **Allan Phillips**: Um, we're building an adversarial review, like it was talked about in Hivemind, where once we develop a transform, we'll have a different agent evaluate that transform, critique it for, uh, against documentation, for issues that might come up, and then propose solutions.

[21:58] **Allan Phillips**: And finally, human- you can't take the human out of the loop. We certainly have several validation checks, um, because these are important systems, they're impo- important codebases to modernize, all right? So, we're trying to speed along modernization of legacy work into modern cloud architecture, line our software teams to speed, uh, to solutions for the Army. So, back to you Mark. Any closing comments?

[22:23] **Mark Munsell**: Thanks Alan, no that was great. Um, yeah, a couple closing comments. I- I think this use case is is a great, uh, example of the power of, uh, the platform, and what you can do with it. I- I was really excited that the Hivemind demo happened earlier today. I think there's a lot of, uh, similar, uh, kind of logic that goes behind the construction of, uh, automated, uh, processes, both with this project, and with Hivemind. You're using a lot of the same functionality within Foundry. You're using AIP logics. You're using automations. AIFDE helps sync everything up. That's how, uh, Allan was able to kind of build this and pull this all together. And at the end, you have a automated workflow that is reusable, that is language-agnostic, that uses the ontology
Here is the verbatim transcript of the spoken words from [23:00] to [25:06] in the video:

[23:00] **Speaker 1:** to kind of build this and pull this all together. And at the end, you have a automated workflow that is reusable, that is language-agnostic, that uses the ontology to continue to build your uh  
[23:14] your your, you know, breadth of knowledge across all these workflows, and take this one black box, which is what we started out with this problem, and be able to translate that to other legacy processes.  
[23:28] We can take this, we can import a new code base, and then using the same lessons learned, the same ontology sets that we've built for this,  
[23:36] you know, give more uh auditability, traceability, and validity to the output in a modernized format, to start to use Foundry to do what they were previously doing on-prem in legacy systems.  
[23:50] Uh but this was all done with the tools that's available that we're going over uh through this uh you know, through this event here. And that uh, you know, the builders, you guys will have access to. Really, it's it's identifying the problem, you know, decomposing it,  
[24:04] getting a list of the tools and capabilities, and figuring out what your automation, what your orchestration of agents works, uh will work, how it will work, excuse me. Uh and then implementing that.  
[24:14] Testing, validating, iterating, and then eventually you get to a point where you're able to take this process, package it, and use it for really anything. Uh any problem that you see that could use these agents,  
[24:28] uh it's not just for code transformation. You can do anything where you want to take some inputs, generate objects, generate a code base of knowledge, and then get that output.  
[24:36] So, I think this is a great example of that. Uh I think uh, you know, we will continue to use uh this sort of framework in future problem sets. Uh, you know, the Army always has problems uh that need to be solved,  
[24:49] and we're looking to continue to, you know, use the platform, use our expertise uh to solve them, and help uh improve the Army every day.  
[24:57] So, that's uh all we've got. Thank you very much.
