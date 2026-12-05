---
event: devcon6
index: 5
video_id: GZHSCMz6Aio
title: "Product Launch: Agent Observability & Optimization | DevCon 6"
url: https://www.youtube.com/watch?v=GZHSCMz6Aio
duration: 16:16
session_type: product-launch
speakers:
  - name: Speaker 1
  - name: Colton
products: [AIP, AIP Autopilot, AIP Logic, Orchestrator, Agent Engine, AIP Inspect, Agent Timeline, AIP Evolve, AI FDE, Ontology]
organizations: []
summary: The session argues that "production ready" agents need observability and continuous optimization, not just primitives such as Agent Engine. A demo in AIP Autopilot follows a Delivery Fulfillment Agent handling an urgent work order, viewed through AIP Logic, the Orchestrator durable-compute ledger, AIP Inspect and Agent Timeline. The second half launches AIP Evolve, which hands an optimization goal, validation strategy and constraints to AI FDE. In the demo it cut latency on a work-order agent by 60 to 90 percent.
keywords: [agent observability, production readiness, telemetry, opentelemetry, agent timeline, aip inspect, aip evolve, latency optimization, evals, model swap, deterministic logic, ontology, multiplayer workflow]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-05-GZHSCMz6Aio.md
corrections: 9
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Agent Observability & Optimization | DevCon 6

## TL;DR
- Being production ready means more than having primitives: agents must be correct, performant and efficient, and their workflows must be debuggable in a multiplayer environment with humans in the loop.
- AIP produces structured telemetry from every agent with no extra logging work, and the Ontology captures what happened in the business process.
- The same telemetry is viewed through AIP Logic, the Orchestrator durable-compute ledger, and AIP Inspect for operational users.
- Agent Timeline zooms out to the lifecycle of one work order; in the demo 83% of the time was spent waiting on a human to respond to a quote, and most token usage sat in a chatbot that could be replaced with a form.
- AIP Evolve is launched as a new product for agentic optimization: it takes a goal, a validation strategy, an action space and an iteration budget, then hands the work to AI FDE, which splits it across subagents.
- In the demo, Evolve cut latency by 60 to 90%, for example from 45 seconds to 8.8 seconds in the three-quote case, via a model swap, a rewritten prompt and deterministic function-backed logic.

## Outline
1. [00:00-03:09] What production ready means
   1.1 [00:31-01:26] Is the agent correct, performant and efficient
   1.2 [01:26-02:09] Is the workflow debuggable and does the outcome suffice
   1.3 [02:09-03:09] Telemetry that creates value without extra work
2. [03:09-06:21] Demo: observability in AIP Autopilot
   2.1 [03:09-04:17] Traces and logs versus narrative
   2.2 [04:17-05:32] Structured output through multiple lenses
   2.3 [05:32-06:21] AIP Inspect
3. [06:21-07:37] Agent Timeline
4. [07:37-09:44] Launch of AIP Evolve
5. [09:44-12:30] Demo: configuring an Evolve run
   5.1 [09:44-10:19] Goal
   5.2 [10:19-11:09] Validation strategy
   5.3 [11:09-12:30] Constraints, action space and iteration budget
6. [12:30-15:30] Evolve results
   6.1 [12:30-13:55] Agent lineage graph
   6.2 [13:55-15:17] Final proposal
   6.3 [15:17-15:36] Validation artifacts
7. [15:36-16:16] Closing

## Transcript

### [00:00-03:09] What production ready means
[00:00] **Speaker 1:** Well, we just saw that we have this amazing, durable layer that can allow us to produce these agents in the field. We have Agent Engine, so that's it, we're production ready, right? We can just go straight ahead. But we really need to ask what it means to be production ready. Even though we have all of these primitives that allow us to build the agent that we want to build, we still have failures in the field, and we want to understand what that means.

[00:31] **Speaker 1:** The first question we often find ourselves asking is, is the agent correct? Is the agent displaying the behaviors that I want my agent to be showing over time? And correctness isn't just whether it is getting to the right outcome. We want to know: is it performant? Is it doing it quickly? Is it being efficient? Is it using too much compute?

[00:55] **Speaker 1:** But in reality, we've spoken about this earlier, we aren't just talking about an agent in isolation. This agent isn't just operating in its own little world. When we're talking about agents on the Ontology, we want to talk about these agents working both in a multiplayer environment, and also with other humans in the loop. So then we have to ask ourselves, is the workflow debuggable? Can you see the life cycle of your Ontology and understand how you got to a terminal state? Is the outcome itself sufficient? Is your process succeeding?

[01:31] **Speaker 1:** We can take a supply chain example, and have a work order that comes in and we can see it was delivered late. To answer why that delivery was late, we need to look at procurement. And if we take the patient discharge example that we've been talking about today, we also need to look at patient intake. Were there decisions that were made earlier that influenced the decisions of humans and agents in the loop as we go along?

[01:57] **Speaker 1:** But in reality, when we start seeing these things in a multiplayer workflow, we don't want to just see our workflow remain static; we want to see it evolve. We want to see it improve as failures happen. Most platforms will give you raw telemetry and expect you to drink from the firehose, but we want to give you a way in which you can derive value from your telemetry. AIP out of the box also provides a way of evolving these workflows, taking this rich, structured exhaust of information and allowing you to process it with no additional work on your side. We're not adding logs ourselves, we're not asking you to think about how you're going to monitor this in the future. The use of our platform gets you to these outcomes sooner.

[02:46] **Speaker 1:** These are the three critical dimensions we're measuring agents by in the platform. There's no homework for you. This telemetry is generated by every agent, and your Ontology captures exactly what happened within your business process. We're not just talking about what log lines got produced when a single execution happened; we're talking about how your organization changed over time.

### [03:09-06:21] Demo: observability in AIP Autopilot
[03:09] **Speaker 1:** I had a few slides, but I think the most compelling version of this narrative is a demo. So I'll be showing what we have in the platform today. I'm starting here in AIP Autopilot, and I told you about a manufacturing workflow. In this example, an urgent request for a rear bench seat came in, and a Delivery Fulfillment Agent has actually fulfilled and created that delivery.

[03:34] **Speaker 1:** We have a load of telemetry on the screen, but I want to focus on the left side. This is your basic expectation from any developer platform. We have traces, and we have logs. We can convert these to OpenTelemetry, we can use them in our observability tool of our liking, but this is a very simple example. If you've ever been in a major incident, and you've got a complex process or a complex agent, there's usually hundreds, thousands of traces on the screen. You're sweating. You don't know exactly what to look at. And the truth is, you don't just want the raw exhaust; you want the narrative that has been produced by it. And this is what we have on the right.

[04:17] **Speaker 1:** Because AIP is producing these structured outputs, we're able to quickly tell what's happened here. In this case, we've had an Orchestrator-managed function that has been handling the creation of this delivery. We've had an action that has changed two objects in my Ontology, and there have been two calls to LLMs. We can even go as far as seeing the specifics of those calls to the LLMs: the requests, the responses, and the token usage. But this isn't telling us the story. We're actually just seeing, still, some version of the raw output. What becomes interesting here is jumping in and seeing this telemetry through multiple lenses, despite the fact that it is a single output.

[05:03] **Speaker 1:** To start with, I wrote this orchestrated function in AIP Logic, and I can see the raw version of this narrative in Logic in terms of the transforms I've written. Then a colleague came on stage and spoke about us having this durable compute layer for Orchestrator, and here I can see the direct ledger of every event that has happened in my durable compute, and whether those tasks started, completed, and when the invocation and process completed.

[05:32] **Speaker 1:** And then finally, introducing AIP Inspect. AIP Inspect is this data made available to your operational user. Your operational user may not need to care about the fact that this is a Logic function, but they do need to rationalize the reasoning and the decisions that an agent made. In this case, I have a summary of this work order that was generated, and as a user, I can go in and look at this agent step, even though this was deeply embedded in an automation that was running a Logic function, that was running an agent internally.

### [06:21-07:37] Agent Timeline
[06:10] **Speaker 1:** I mentioned this is just one isolated piece of telemetry. We actually are talking about a narrative and what happened to this work order over time. This allows me to take a step back and introduce Agent Timeline.

[06:26] **Speaker 1:** Once we zoom out and look at the lifecycle of this particular work order, we see that the concept of optimization and performance has many factors. In this narrative, this is my individual trace that represented delivery fulfillment. But 83% of the time was waiting for me to respond to a quote, when a Request for Quotes was created. I'm sorry, it was early in my day. And we can even see there's a large amount of token usage, but the majority of that token usage sits in my chatbot. So an optimization here may not be just trying to take token usage out of individual agent executions or trying to create efficiencies. It may be as simple as replacing this chatbot with a form.

[07:15] **Speaker 1:** I've shown a zoomed-out narrative of a single Ontology object, but once you have this agent running in the field for a long time over multiple cycles, you start to create a rich substrate of information that we can start to evolve this workflow with. I'm going to go back to this particular trace, and I'm going to pass over to Colton, who's going to talk about how we evolve these in the platform.

### [07:37-09:44] Launch of AIP Evolve
[07:41] **Colton:** Awesome. I want to take us back to the domain context that this demo is operating in. As my colleague was saying, this is a really, really urgent work order that's coming in. Now that we have all of this rich observability infrastructure, we can tell that this human-agent system works. But as many of you know, getting an AI system to just work is not sufficient. It doesn't matter if it just works today; it has to work tomorrow. It also has to work the next day, and then the next day, and then the next day. It has to keep working. That's what production means. But also, ideally, it's getting better over time. It's getting faster, it's getting cheaper, it's improving quality over time.

[08:21] **Colton:** I'd like to drill down into this. As we're looking at this trace, my colleague was saying this is a really urgent work order. If I look at how long this particular agent took to run, it was 32 seconds. That is not fast enough. To solve that, there are so many different options we need to explore. We have all of this rich infrastructure to see this trace and understand what's costing latency where. But if I were to go in myself and try to fix this problem, I'd have to think through a bunch of different ideas of how to optimize. I'd have to figure out, if I make any of these changes, is it going to break anything upstream or downstream? I have to really think about the end-to-end system, the human on the other end of this agent. And I'd have to be really, really sure of all of these changes.

[09:05] **Colton:** That takes a lot of time. Imagine doing that across not just one agent, but maybe a handful, maybe dozens, maybe hundreds, maybe thousands. And each of these agents is getting more and more embedded into your operations. So that's why I'm extremely excited to launch AIP Evolve, which is our new product for agentic optimization.

[09:22] **Colton:** It can take any of your AI systems, and it will deploy teams of agents against those to optimize any objective that you have to make your AI systems better. Whether you are trying to bring down token costs, whether you're trying to make something faster, like we'll do here, or improving quality as measured by your evals, Evolve can do that, and it can do that within the context of your organization.

### [09:44-12:30] Demo: configuring an Evolve run
[09:44] **Colton:** I want to show you what that actually looks like in product. I'll click this button up here as we're looking at this execution. This will take us to AIP Evolve. It'll load for a second here, but it's capturing all of that context from that rich observability layer that we were just looking at. The first step of starting one of these optimizations with Evolve is to define what your goal is. You can see there's a bunch that comes out of the box here, something like optimizing cost, optimizing your eval scores. In this case, we know we want to optimize for latency, try to bring that from 32 seconds down to whatever the fastest version of this agent could look like. That's the first thing. That's our North Star that Evolve is going to operate against and work towards.

[10:19] **Colton:** Once we've set that North Star, we have to think about, as Evolve does this work, how can we make sure that it doesn't break anything in the meantime? How does it validate itself as it performs this work agentically? Here we can select whether we have existing evals we want to use or if we need AIP Evolve to generate some new ones for us. It can look at your actual Ontology data, your actual production runs, again rooted in all of this observability infrastructure, and it can choose what good evals might look like based on the complexity of your use case. You can choose how many tests you want to configure. You can also think through, do I have metrics I already know about, or do I want Evolve to do some sort of LLM-as-a-judge side-by-side comparison? That's all fair game here. You can also configure how much output divergence is acceptable: whether you need it to match behavior exactly, whether some level of semantic difference is okay, or if you just want Evolve to decide.

[11:09] **Colton:** Finally, after we've configured that validation strategy, we have to think about, as Evolve optimizes towards this North Star objective of optimizing latency in this case, what constraints should we put on the agent? What changes is it allowed to make? What's that action space? For example, in this case, I know we're using LLMs, so maybe a model swap could bring down latency. We can swap to something that's faster, cheaper. Maybe, as we do so, we'll need to tweak the prompt and update our instructions, because every model has its own quirks. Maybe there are broader things we need to consider, like complete architectural changes of the agent, maybe redesigning what deterministic work looks like versus agent-backed work. Maybe we need to think about how we change the harness, the tools, all of those definitions, all of those different components we were seeing in the agent stack around the agent that makes it perform effectively. I'll keep all of those in scope. And then finally, I can set my iteration budget. Here I'll just say Evolve can operate for five iterations before it has to quit and report back.

[12:04] **Colton:** So I've set all of that up. The next step here is just to hit this big purple Evolve button. What this does is it starts handing off all of this work, with all of that configuration, to AI FDE, which is then going to manipulate the platform for us. It's going to divide the work into subagents, trying to parallelize it as much as possible. And then it's going to relentlessly pursue this objective that we set, with all of the constraints that we have in mind. You can see it's already getting started. There are some other components of this. We'll talk a lot about them throughout DevCon, so I'm not going to go too much into the weeds of what this skill document you're seeing is, or any of this Ontology context.

### [12:38-15:36] Evolve results
[12:38] **Colton:** I have already run this particular optimization on this agent, so I want to fast-forward to what it looks like in Evolve after everything's all said and done. This is AIP Evolve, the app. You can see this is the final proposal it came up with. But before we get into this, I want to show you the ledger of the work that Evolve performed throughout this optimization.

[12:58] **Colton:** You can see here the agent lineage graph, where each node represents a different iteration Evolve went through as it was trying to optimize. Each thing here is a different step where it's trying to figure out what should I change, how should I validate it. I can expand it, and you can see each of the different subagents that were produced along the way: everything from early discovery of the function, what model it was using, how my agent is performing, what downstream actions are being called. And then you can see as it progresses, it starts launching these experiments. It's trying to do things like swapping to a really small model and seeing how that performs. It's trying to remove some tools, seeing if we can extract that into deterministic logic. It's tracking all of these insights and the actual artifacts it's producing, like, for example, a branch with an optimization idea as it works. All of this is happening in parallel, so it's trying out different options for optimization. Then it's running the evals that it built, and then it's continually pruning options, keeping things that are working.

[13:55] **Colton:** Finally, this is the final proposal view. Ultimately, what Evolve was able to deliver here is that it was able to cut latency by 60 to 90%, varying based on how complex the work order was, how many quotes it had, and so on. In that three-quote case, it was an 81% latency drop, from 45 seconds to 8.8 seconds. So much better than my colleague's version. As we scroll through this proposal, we can see exactly what changed, and why, and how we validated it.

[14:24] **Colton:** First, there was a model swap from GPT-5.5 to GPT-5.4 mini. That definitely made things faster. As it did so, it had to rewrite the prompt to make GPT-5.4 mini actually perform at the bar that we were holding with that larger, more expensive frontier model. You can see it has all of this detail in here about what details it should include based on how GPT-5.5 was performing.

[14:46] **Colton:** There are also some more architectural changes that it goes into. Specifically, it replaced one of the tools that the model was calling with totally deterministic, function-backed logic that was inline in the Logic function, such that we didn't have to dynamically query data from the Ontology. We could just pre-fetch it and put it into the agent's context. That was one gain that we had. And then we also extracted some of the AI-based logic out of the loop that my colleague was showing earlier throughout those traces, so we're reducing duplicate work.

[15:15] **Colton:** As we keep scrolling, we can see how it validated all of this. It chose different test cases stratified based on different levels of complexity in the Ontology. We'll talk a lot more about that in a second. You can click into any of these artifacts and see what these evals looked like, what the metrics configured were, whether it was just doing side-by-side comparison. If you really want to get into the weeds, you can see the tables and all of the side-by-side differences here as we scroll through.

### [15:36-16:16] Closing
[15:36] **Colton:** To take a big step back, Evolve is this new layer of AIP that lets you pursue these optimization objectives so that you can improve your agents over time, whether that means latency, cost, or performance in general. Evolve is here for you to deploy against your AI use cases in production. The way it is so powerful is because it is all rooted in the Ontology, the domain model of your actual organization, and this rich observability layer of AIP, which has all of the information you need to see what's going on, what's working, and what's not working. That's how AIP Evolve lets you compound. So, thank you, everyone.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Demo scenario | Urgent request for a rear bench seat; Delivery Fulfillment Agent created the delivery | 03:17 |
| Single execution contents | One Orchestrator-managed function, one action changing two Ontology objects, two LLM calls | 04:24 |
| Time waiting on a human response to a quote | 83% of the work order lifecycle | 06:44 |
| Baseline agent runtime | 32 seconds | 08:21 |
| AIP Evolve launched | New product for agentic optimization | 09:05 |
| Iteration budget in demo | Five iterations | 11:56 |
| Latency reduction | 60 to 90% depending on work order complexity | 13:56 |
| Three-quote case | 81% drop, 45 seconds to 8.8 seconds | 14:03 |
| Model swap | GPT-5.5 to GPT-5.4 mini, with prompt rewritten | 14:24 |
| Architectural change | A model-called tool replaced by deterministic function-backed logic with pre-fetched Ontology data; duplicate AI logic removed | 14:46 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:08 | Agent Engine | Agent Engine | high | Matches canonical name (no change) |
| 03:17 | AIP Autopilot | AIP Autopilot | high | Matches canonical name (no change) |
| 07:50 | Jago / Jay / Jeg | my colleague (Speaker 1, name not resolved) | low | Colton's references to the first speaker's name are inconsistent in ASR ("Jago", "Jay", "Jeg"); neutral wording used |
| 05:14 | John came on stage | a colleague came on stage | low | Name likely misheard or not a stated speaker; neutralized |
| 12:09 | AIFDE | AI FDE | high | Canonical product spelling |
| 12:06 | hip—step | step | high | ASR fragment |
| 14:08 | 81% of late—of latency drop | an 81% latency drop | medium | Disfluency; note 45 s to 8.8 s computes to about 80%, figure kept as stated |
| 14:38 | GPT-5.4 was, or 5.5 was performing | GPT-5.5 was performing | medium | Speaker self-corrected |
| 09:16 | AIP Evolve | AIP Evolve | high | Matches canonical name (no change) |
