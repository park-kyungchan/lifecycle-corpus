---
event: devcon2
index: 2
video_id: TySnDdKz-DY
title: "Product Launch: Ontology-Driven Agents | DevCon 2"
url: https://www.youtube.com/watch?v=TySnDdKz-DY
duration: 23:09
session_type: product-launch
speakers:
  - name: Unknown speaker 1
  - name: Natasha Armbrust
    role: Software Engineer, AIP Agents team
  - name: Jerome Powell
products: [Palantir, AIP, AIP Threads, AIP Agent Studio, Ontology, Foundry, Workshop, Code Repositories, OSDK, Automate]
organizations: [Federal Reserve, Federal Open Market Committee]
summary: Natasha Armbrust, a software engineer on Palantir's AIP Agents team, introduces a four-tier framework for adopting Ontology-driven agents alongside several new AIP capabilities at DevCon 2. Using a financial analyst workflow tracking Federal Open Market Committee meetings and Jerome Powell press conferences, she demonstrates progressing from Tier 1 ad-hoc analysis in AIP Threads to Tier 2 task-specific agents, Tier 3 agentic applications, and Tier 4 automated agents. Key feature announcements include bringing custom models and relevant chunks mode to AIP Threads, custom retrieval context functions with citations, deterministic output variables in AIP Agent Studio, and publishing agents as functions for Automate and evaluation suites.
keywords: [agents, ontology-driven agents, aip threads, aip agent studio, rag, evaluations, automate, workshop, citations, financial analysis, devcon 2]
source: palantir/raw/talks/devcon2/devcon2-02-TySnDdKz-DY.md
corrections: 3
transcript_source: gemini-video
writer_model: gemini-4-hydrogen
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Ontology-Driven Agents | DevCon 2

## TL;DR
- Natasha Armbrust defines an agent as a system that accomplishes a task and outlines a four-tier progression: Tier 1 Ad-hoc Analysis, Tier 2 Task-specific Agent, Tier 3 Agentic Application, and Tier 4 Automated Agent.
- AIP Threads now supports bringing your own custom or fine-tuned language model with streaming and citations, plus a relevant chunks mode that automatically chunks, embeds, and indexes documents when exceeding LLM context windows such as GPT-4o's 128,000-token limit.
- Task-specific AIP Agents can pull from Ontology context for automatic document syncing and support custom retrieval context functions while preserving UI citations.
- Agentic applications in Workshop or OSDK apps can use a new deterministic output variables feature in AIP Agent Studio so the LLM does not have to invoke an update-state tool for every state change.
- AIP Agents can now be published as functions for use in Automate, Code Repositories, Workshop, and evaluation suites to enable test-driven development and automated email workflows.

## Outline
1. [00:06-00:29] Introduction
2. [00:29-04:06] Defining Agents, Architecture, and the Four-Tier Framework
   2.1 [00:29-02:01] What Is an Agent?
   2.2 [02:01-02:59] AIP Agents Architecture
   2.3 [02:59-04:06] Four-Tier Adoption Framework Overview
3. [04:06-10:09] Demo Setup and Tier 1: Ad-hoc Analysis with AIP Threads
   3.1 [04:06-05:05] Financial Analyst Scenario (FOMC)
   3.2 [05:05-07:35] Citations and Bring Your Own Model in AIP Threads
   3.3 [07:35-08:57] Relevant Chunks Mode for Large Contexts
   3.4 [08:57-10:09] Upgrading a Threads Configuration to an AIP Agent
4. [10:09-13:39] Tier 2: Task-Specific Agents
   4.1 [10:09-12:03] Ontology Context and Automatic Document Syncing
   4.2 [12:03-13:39] Custom Retrieval Context Functions with Citations
5. [13:39-18:59] Tier 3: Agentic Applications
   5.1 [13:39-17:07] Video Analysis Dashboard and Multi-Agent Interplay
   5.2 [17:07-18:59] Under the Hood: Application State, Output Variables, and Debugging in AIP Agent Studio
6. [18:59-23:09] Tier 4: Automated Agents, Evaluations, and Closing
   6.1 [18:59-21:21] Publishing Agents as Functions with Automate
   6.2 [21:21-22:45] Agent Evaluation Suites and Feedback Loops
   6.3 [22:45-23:09] Summary and Closing

## Transcript

### [00:06-00:29] Introduction

[00:06] **Speaker 1:** All right. I'm really excited about these next two sessions, 'cause they go hand in hand. First we're going to learn a little bit more about some of the new capabilities in agents, and how they make it even easier to have AI operate the applications that you've been building, and then add automation. And then we'll see what that looks like in production. To kick us off, here's Natasha.

### [00:29-02:01] What Is an Agent?

[00:29] **Natasha Armbrust:** Hi! Hello everyone! You all look wonderful. I'm really excited to be here today to kick off day two of DevCon 2. Great. So, I want to start here by talking about Ontology-Driven Agents. And my name's Natasha Armbrust, I'm a software engineer here at Palantir, and I'm on the AIP Agents team.

[00:54] **Natasha Armbrust:** So I think it's helpful to start by just defining what an agent is. It's a buzzword in the industry today. Everything's an agent, nothing's an agent. The working definition I like to use: it's a system that can accomplish a task for you. And in this way we're defining the agent in terms of its outcome, not the tech involved. And so if you start to think about what would you need to accomplish tasks, if someone new joined your team, they would probably need a detailed set of instructions. They would need task-specific context, maybe that's training documentation, that's emails, videos, images. They would need the ability to take action, send an email, open a ticket, resolve a ticket. You would hopefully have some evaluation metric for that person, and ideally they would be improving over time and ramping up to your team. And I'll argue that these are actually the crucial pieces that LLMs need in order to accomplish tasks.

### [02:01-02:59] AIP Agents Architecture

[02:01] **Natasha Armbrust:** So to give you some of an idea of one version of an agent—there are many different versions—this is the architecture of AIP Agents. And I know the font's small here, but I think the point that I want to make is that the LLM is a very important part of the system. It's the brains of the operation of AIP Agents. It's the agentic runtime. But it's just one piece of what's going on in the system. We also need retrieval context in order to give the LLM the relevant information for the task at hand. We need to give the LLM tools in order to perform actions, query our Ontology. We also need to give the LLM the ability to read and write to application state, to deploy it in the UI for the right task. And finally, we'll store a conversation log between the LLM and the user. So there's a lot of scaffolding around actually the Large Language Model in order to make them useful in the enterprise.

### [02:59-04:06] Four-Tier Adoption Framework Overview

[02:59] **Natasha Armbrust:** And so what I would like to do in this presentation is actually demo going through how to add agents to the workflows that you're building, or your own jobs. 'Cause I think it's really hard to actually think about how do you go from more of an ad-hoc analysis, co-pilot workflow to actually automating your agents. And so what we'll do is we'll step through a framework that can help you think about how to add agents to your own workflows. We'll start with Tier 1, Ad-hoc Analysis, and we'll go all the way up to Tier 4, which is an Automated Agent. And as I'm stepping through each of these tiers, moving up in automation and complexity, I'll also be announcing new features that we've built on the AIP Agents team that let builders, you all, add flexibility and customization to the agents that you're building. So I'm really excited. One of these features is actually beta just here for you guys at DevCon 2, so I'm excited to jump into it.

### [04:06-05:05] Financial Analyst Scenario (FOMC)

[04:06] **Natasha Armbrust:** And so right now I'll move over to the demo. For this demo, I'll cast myself in the role of a financial analyst, and I need to pay attention to the Federal Reserve. Specifically, the Federal Open Market Committee. This is a committee that meets every six weeks, and they decide on monetary policy and the federal funds target range. So some things that I might need to do from the results from these meetings: I might need to send a client communication report; I might need to determine if the asset allocation of my firm is correct. These meetings are very important to understand how markets are moving. And if anyone in the crowd is a financial expert, I am not, so if this is a simplification of the process, bear with me 'cause I think there's some general pieces to part of this demo that we can take away.

### [05:05-07:35] Citations and Bring Your Own Model in AIP Threads

[05:05] **Natasha Armbrust:** So I'll start here in the demo in AIP Threads, which is a new product we built in the AIP platform that lets us do ad-hoc analysis. In Threads, I can easily drag and drop documents from my desktop into the product. And what I'm doing here is I'm including all of the Federal Open Market Committee minutes of the meetings for the past year. And I can ask a question of these documents. Forgive my quick typing here. I'll zoom in, but basically I'm asking, "Can you give me a summary of the current minutes and also how do the old minutes foreshadow the current results?" And this is something that maybe the first minutes, if I wanted to get answers from that, that would take me, you know, it's around a 20-page document, so that would take me maybe half an hour, but now that I start to add all of the previous minutes from the year, I mean this is something that would take me hours to do by myself.

[06:29] **Natasha Armbrust:** And in Threads we have citations, so I can go back to the relevant context, confirm where the LLM is actually getting this context, I can dig deeper for further analysis, confirm that the LLM's not hallucinating. And in Threads, the tool is model agnostic, so you can bring the model that you want for the task at hand. And the feature that we are releasing in Threads is also the ability to bring your own custom model. So if you have a fine-tuned model, or if you have a small language model, you can bring it into Threads. And as you bring your own model and add that customization, user experience is not degraded. We support streaming, so users will get the same experience if you plug and play your own brain of the operation. So here I'm selecting a fine-tuned one, and getting the same citation, the same results from a different large language model.

### [07:35-08:57] Relevant Chunks Mode for Large Contexts

[07:35] **Natasha Armbrust:** The other feature I want to talk through in Threads is the ability to go into relevant chunks mode. So one thing that you'll notice about LLMs is they have context windows, and you can exceed their context windows. And so in Threads here, if I exceed the LLM's context window—128,000 tokens for GPT-4o, for example—then we can move into relevant chunks mode. Let me upload those documents again. What relevant chunks mode does is behind the scenes, no Ontology, no pipeline needed, we will chunk, embed, index those documents for semantic search. So document size is no longer a limitation to asking questions of your documentation. This takes a little bit longer. And I was not planning to show this on stage, so hopefully these will load in a second here. Perfect.

### [08:57-10:09] Upgrading a Threads Configuration to an AIP Agent

[08:57] **Natasha Armbrust:** So in Threads here, I have this ad-hoc analysis tool. It's really powerful. I can start to get answers quickly from my documentation. But I might want to do more. Maybe I want to share this Threads configuration with my full team. And I don't want to have them to have to upload these documents again; these are saved as media sets in the platform. And so what I'll do actually is upgrade this Threads configuration to an AIP Agent. AIP Agents are Compass resources in the platform, and so they have the permission structure of AIP, but they also have a lot more tooling. Agents become really powerful. What I want to show is that this agent has the documents that I added in Threads there, and I can easily pull it back into Threads, and anyone on my team could do this as well.

[10:00] **Speaker 1:** So instead of needing to go and have everyone go through, find the minutes, download it, maybe keep a running document folder of this, you can just have that bundled up in one place.

### [10:09-12:03] Ontology Context and Automatic Document Syncing

[10:09] **Natasha Armbrust:** Yeah, exactly. Often times you probably actually do want to create a custom UI, and we'll do that in a second here, but not always. And in that case, you can just drag and drop it back into Threads and ask the same questions. So this is the Tier 2 workflow, just to recap. Tier 1 was that Ad-hoc Analysis, and we allowed you to bring your own model now. Tier 2 is a Task-specific Agent. And in this tier, I want to show you all of the cool things you can now do once you have agents.

[10:51] **Natasha Armbrust:** So once I have an agent, I can bring in not only this document context, but Ontology context and a new context mode, which I'll show in a second here. We have tools—you can query your Ontology, you can run actions, you can run any function in the platform, we have a robust versioning system, you can evaluate your agents, which I'll show a bit later, and you also are able to pull that agent into other places in the platform.

[11:20] **Natasha Armbrust:** One thing I might want to do here, so I have these documents. I don't really want to have to change my agent configuration every time my documents change. I just want the agent to be able to run with the latest updated documents. And so what I can do actually is move to Ontology context, and I'll take my documents and I could put them in a pipeline and bring them into the Ontology, I could have a data source connection to my underlying source, and with the build system in the Ontology, then you can now create your agent and your agent doesn't have to change when your documents change.

[11:55] **Speaker 1:** So this can be, as new minutes come up, they are automatically synced in so you don't need to go and do that manual work, but you can get started by just dragging in those documents.

### [12:03-13:39] Custom Retrieval Context Functions with Citations

[12:03] **Natasha Armbrust:** Exactly, exactly. And I might want to go even farther, which is I want to customize the retrieval context that my LLM has for the specific task at hand. There's a whole industry around retrieval context, retrieval augmented generation, and the strategies involved there—query reranking, query rewriting—and what we have found from feedback on AIP Agents is that people want that tremendous amount of flexibility to bring the context that they need for the task at hand. So, we've written already a function here and I'll just pull it in, but what that's doing is actually using the document chunks that I've already brought into the Ontology from these Federal Open Market Committee minutes, and it's doing a query rewrite, but you can see the code and write any code you want and give that retrieved prompt to your agent. We also have the support for citations, so you don't degrade user experience when you increase customizability of your agent. So for example here, we'll see that I get the same citations back to the pages in the document that I had before.

[13:25] **Speaker 1:** So that plumbing work of having to figure out, "All right, if I do want to do custom retrieval, add complexity in how I bring in the relevant documents," I don't need to also go reimplement the entire UI on top of that. I can keep using some of that.

### [13:39-17:07] Video Analysis Dashboard and Multi-Agent Interplay

[13:39] **Natasha Armbrust:** Exactly, exactly. But as you see here, we're still in some of a chat experience, and we probably actually want to deploy this agent in the UI that's right for the task at hand. So maybe I have a dashboard here that I use—zoomed in, it's hard to see the video, but—that I use to watch the Federal Open Market Committee press conferences. These press conferences happen after the meeting, and Jerome Powell talks about the monetary policy that was decided in the meeting. And these are really dense with information. So maybe I have a dashboard in Foundry already that lets me watch these videos, maybe I can create my client communication report from this, but I actually want to start to automate away the clicks in this application. I want to create an agentic application.

[14:36] **Natasha Armbrust:** What I'll do is show you actually the application working with the agent in it. We'll explore some of the cool features and then we'll go under the hood. So with this agentic application, I can select the video at hand and auto-send a prompt to my agent to summarize the video that I've selected, so no typing needed here. Just like in the document case where we had citations back to the relevant chunks in the document and pages that were used, we have the same thing in the video case, where we can cite the timestamps that the LLM is pulling from. So in this case, "The Federal Reserve lowered its policy rate by a full percentage point over the course of three previous meetings." Let's check that out.

[15:22] **Jerome Powell:** ...previous meetings, we lowered our policy rate by a full percentage point from its peak. That recalibration...

[15:29] **Natasha Armbrust:** So I'm able to dig into any of the context in the video that the LLM pulled from. Some of the other things I can do here: this metric is also fed by an AIP Agent. That agent is specifically prompted to look at the metrics in the video, the federal funds target range and the unemployment rate. And one thing I can do here is I can click on this metric, in real time confirm where the LLM got the information from the video. And so we are able to get citations back into that video. Here we see that "you're at 4.1 on unemployment rate." Let's look at that.

[16:14] **Jerome Powell:** ...feeling in that. But, overall, this is a good labor market. You're at 4.1% unemployment. That's just...

[16:24] **Natasha Armbrust:** So you can have this interplay between multiple agents in your application. What are other things I can do here? Let's compare this press conference to the press conference that happened last year at the same time. So this is something that would take me hours to do by myself, watching both of the videos and then comparing and contrasting. The LLM can help me do that with one click. And just like in the case of one video, I can have citations back to both videos in the context and look at both of them in the same application. So we're starting to get a really powerful experience with our agent and getting it in the right UI for the task at hand.

### [17:07-18:59] Under the Hood: Application State, Output Variables, and Debugging in AIP Agent Studio

[17:07] **Natasha Armbrust:** But let's dig under the hood: what are we actually doing here that's allowing us to create this agentic application? Specifically, there's some new features we've released on the AIP Agents team. I've got my embedded agent here, and it has access to the application state, specifically the selected videos from the video that I've selected here, whether that's the video I'm comparing with or the active video. And it also has an output variable. We've recently released the feature of output variables because before in the agent, the LLM had to access every single application variable. And if you wanted to update the application state, the LLM also had to run an update application state tool, which is still available if you want to use it, but not always do you want the LLM to have to do that. That adds inefficiency to the system for something that should sometimes be done deterministically. So in this case, the configuration my agent has is that the clicked-on citation is actually an output variable that deterministically gets updated.

[18:19] **Natasha Armbrust:** So if here I ask it to "tell me about the videos," you can debug all of this in AIP Agent Studio itself. We have this debug application state panel, but it's going to give me a citation and you'll notice that on the side here—let me zoom in a little bit less—I have the Ontology context citation, and if I click on a specific part, a specific chunk, that gets overridden and that's the new updated value, and you can pull that back into your application. So you can have this really rich application experience with this new feature that we've released with the variable outputs.

### [18:59-21:21] Publishing Agents as Functions with Automate

[18:59] **Natasha Armbrust:** So we've gone through Tier 1, Ad-hoc Analysis. We've moved over to creating Tier 2, a Task-specific Agent. We then went to putting that agent in an application and creating an Agentic Application, the Tier 3 workflow here. This works—I showed you here for Workshop, but you can also pull it into any third-party app, OSDK app; we have platform APIs and OSDK support. And in there you were able to bring your own application context and update any application context. But let's go one more step farther. Let's create an Automated Agent. And so this press conference happens every six weeks, and maybe I don't actually need to jump into my application each time. Instead, what if I actually just need to check out the results if an anomaly happened? So instead I would like the agent to meet me where I'm at, which is in my inbox.

[20:03] **Natasha Armbrust:** And we've released the ability to actually do this directly in the Palantir platform with Automate and Agents. So we'll jump back over to the demo here. You can now publish your AIP Agents as a function. When you publish them as a function, you can pull them into Code Repositories, you can pull them into Automate, into Workshop. And I have an automation set here to run, and if I look at that automation, it's giving my agent function a simple task prompt to give me the summary and some of the key metrics in the video. And that automation ran this morning. And if I look at this automation here, I see it gave me a summary, it gave me some key metrics. And let's say I actually do detect an anomaly, I do want to jump back in, I can click this button, "Continue analysis." That jumps me back into my application with the session pre-started with that email response, and I can dive deeper for more analysis here. And so just as we went up the tiers and went from Ad-hoc Analysis to Automated Agent, we can also go back down the tiers.

### [21:21-22:45] Agent Evaluation Suites and Feedback Loops

[21:21] **Natasha Armbrust:** One of the things you can now do as well with agents published as functions is you can pull them into evaluation suites. So one of the pieces I talked about in the beginning was, what do you need to actually accomplish tasks? And one of these core pieces is actually evaluations. We've talked about this a lot at DevCon, and so it will be no surprise that you can now evaluate your agents. I'll just show you really quickly one of those that I've created already for my metrics agent. So for my metrics agent I've created an evaluation suite. It's supposed to respond with the right metrics each time, so I can start to have test-driven development for AI. One of the feedback loops I even got while making this demo was that my agent, Claude, kept apologizing when I gave it a video and I was not quite sure why, and I realized it was a part of my prompt that had told it around—I used the word "videos" but it was getting "video chunks," and it got confused so it kept apologizing to me. That's a small version of a feedback loop, but that's kind of what you would expect is you want to improve the interaction over time.

### [22:45-23:09] Summary and Closing

[22:45] **Natasha Armbrust:** So what did we do here? We'll jump back to the tiers. We went from Tier 1, Ad-hoc Analysis, all the way up to Tier 4, Automated Agent. This might not always be how you create your agents, but this is one framework for how to think about adding agents to the workflows you're building.

## Key facts
| Fact | Value | Time |
| --- | --- | --- |
| FOMC meeting frequency | Every 6 weeks | [04:06] |
| Example FOMC minutes document length | Around 20 pages | [05:05] |
| GPT-4o context window size example | 128,000 tokens | [07:35] |
| AIP Threads new capability | Bring your own custom or fine-tuned model with streaming and citations | [06:29] |
| AIP Threads large-document mode | Relevant chunks mode (automatic chunking, embedding, and indexing) | [07:35] |
| AIP Agents storage type | Compass resources with AIP permissions | [08:57] |
| Tier 2 retrieval enhancement | Custom retrieval context functions with citation support | [12:03] |
| Federal Reserve policy rate cut cited in video demo | Full percentage point over 3 previous meetings | [14:36] |
| Unemployment rate cited in video demo | 4.1% | [15:29] |
| Tier 3 state update enhancement | Output variables for deterministic application state updates | [17:07] |
| Tier 4 automation and testing capability | Publish AIP Agents as functions for Automate, Code Repositories, Workshop, and evaluation suites | [20:03] |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
| --- | --- | --- | --- | --- |
| [15:29] | federal fund target range | federal funds target range | high | Match FOMC terminology stated earlier at [04:06] |
| [18:19] | Agent Studio | AIP Agent Studio | high | Canonical product name |
| [20:03] | code repositories | Code Repositories | high | Canonical product name |
