---
event: devcon7
index: 2
video_id: ZZEv9ZwtVXw
title: "Agent Stack | DevCon 7"
url: https://www.youtube.com/watch?v=ZZEv9ZwtVXw
duration: 25:20
session_type: product-launch
speakers:
  - name: Natasha Armbrust
    role: Group lead, Palantir
  - name: Xin Yi
    role: Group lead, Palantir
products: [Agent Builder, Agent Manager, Agent Engine, Orchestrator, Agent SDK, Ontology, AIP Logic, Chatbot Studio, OSDK, Workshop, Ontology SQL, Automate]
organizations: [Palantir, Agent Air]
summary: Natasha Armbrust and Xin Yi launch Agent Builder and Agent Manager, completing the Agent Stack introduced at the previous DevCon. Using an airline rebooking agent, they present five lessons from production agents and model the agent as a state machine built on sessions, context items and events. A demo shows a basic Agent Builder agent improved with logic before the agent runs, custom tools and a code execution sandbox, with a chart of speed, quality and cost across heavy, medium and light models. Natasha then shows Agent Manager debugging, an Agent SDK agent, Automate-driven live-update events and adapters for existing SDKs.
keywords: [agent stack, agent builder, agent manager, agent engine, orchestrator, agent sdk, sessions, context items, events, code execution, custom tools, ontology, state machine, observability]
source: palantir/raw/talks/devcon6-7/transcripts/devcon7-02-ZZEv9ZwtVXw.md
corrections: 9
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Agent Stack | DevCon 7

## TL;DR
- Agent Builder (low-code) and Agent Manager are launched; they complete the Agent Stack of Ontology, Orchestrator, Agent Engine, Agent SDK, Agent Builder and Agent Manager.
- Five production lessons: tasks take time, trust is the biggest bottleneck, failures happen mid-task, one agent design does not fit every workflow, and mistakes repeat without feedback.
- The agent is modeled as a state machine around three concepts: sessions, context items (strongly typed) and events.
- In Agent Builder, running logic before the agent, custom tools and a code execution sandbox replace prompt hacks and make a basic agent faster, cheaper and more reliable.
- With code execution, a medium-weight model slightly outperformed and ran slightly faster than a heavyweight model; an Astra session costs about 10 times a Sol session.
- Agent Manager gives out-of-the-box debug views, timelines and historical snapshots for agents built with Agent Builder, the Agent SDK or adapters for common existing SDKs.

## Outline
1. [00:00-00:10] Introduction
2. [00:10-04:01] Launch and the five lessons
   2.1 [00:10-00:50] Recap of the last DevCon and launch announcement
   2.2 [00:50-03:55] A rebooking agent and five lessons
3. [04:01-06:55] The Agent Stack architecture
   3.1 [04:41-05:32] Layers of the stack
   3.2 [05:32-06:55] Agent as a state machine: sessions, context items, events
4. [06:55-10:10] Demo: Agent Air rebooking app
5. [10:10-18:52] Improving an agent in Agent Builder
   5.1 [10:10-11:34] Problems with a basic agent
   5.2 [11:34-12:25] Logic before the agent runs
   5.3 [12:25-14:05] Custom tools
   5.4 [14:05-15:35] Code execution tool
   5.5 [15:35-18:52] Speed, quality and cost results
6. [19:00-22:37] Agent Manager and an Agent SDK agent
7. [22:37-23:41] Integrations and adapters for existing SDKs
8. [23:41-25:20] Recap and closing

## Transcript

### [00:00-00:10] Introduction

[00:00] **Natasha Armbrust:** This is our presentation on the Agent Stack. I'm Natasha Armbrust, a group lead here at Palantir.

[00:06] **Xin Yi:** And I'm Xin Yi [?], also a group lead at Palantir.

### [00:10-04:01] Launch and the five lessons

[00:10] **Natasha Armbrust:** At last DevCon, we introduced the Agent Stack, and our pro-code Agent SDK, built from what we learned deploying agents into production alongside our customers. Many of you in this very room. We dove into Orchestrator, Agent Engine, and the Agent SDK. And at the end, I teased two new products, Agent Manager and Agent Builder. Well, today, they're here, and I'm excited to launch both. We'll walk through how the Agent Stack models agents, build an agent with Agent Builder, and see all the capabilities you get once you have an agent.

But first, I want to go back to basics. The Agent Stack was built around a simple question: What does it take to make an agent work in production? To figure this out, let's look at a simple version of an agent. This agent rebooks passengers onto new flights after cancellations and ground delays. We'll use this workflow throughout the presentation. It's a good proxy for any workflow with changing conditions, multiple participants, and systems that need to coordinate. This agent is built using an open source SDK. It's basically a model with tools and a while loop. And this might be what you'd start off with if you're trying to build an agent. But what if the tool call fails? What if another ground delay comes in while the agent is working? What if an operator needs to approve a rebooking? Or something goes wrong, and we need to understand what happened? These are the problems that arise when you bring agents into real operational workflows. They aren't edge cases. It's how the world works: distributed, concurrent, and prone to failure.

As we deployed more agents into production, we saw these same challenges across very different workflows. And it led to a series of five lessons that each shaped a requirement for how agents need to work. First, tasks take time. Real work is ongoing, and the agent needs to stay with the task as it evolves. That opens up our agents to do more consequential work, like following a situation over days or weeks, and responding as changes occur. Second, trust is often the biggest bottleneck, not intelligence. If an agent says it rebooked your passengers, you need to know who moved on to which flights and why. Trust comes from being able to verify the agent's work. Third, failures happen mid-task. Models and tools will fail along the way. If you've ever built an agent, you know how common this is. A transient network failure can't mean a passenger never gets rebooked. Fourth, one agent design doesn't fit every workflow. For our rebooking agent, exploring alternative routes might be open-ended, committing a booking might follow a tightly controlled sequence, and an expensive hotel booking might require an operator's approval. Those need very different patterns of control, and so the workflow shapes the agent. And finally, mistakes repeat without feedback. How many times have you given your agent the same instructions only to have them mess up the next time? If you're doing this, you and your agent are living in Groundhog Day: the same mistakes over and over.

[03:55] **Natasha Armbrust:** I'd argue the feedback loop matters just as much as the agent loop.

### [04:01-06:55] The Agent Stack architecture

[04:01] **Natasha Armbrust:** Taken together, these lessons made us rethink agents as a whole system, from how they run and recover, to how people interact with them, to how developers build them. We had powerful pieces already. AIP Logic let us run AI workflows headlessly. Chatbot Studio gave us interactive experiences. And our work with agents in code showed us how much flexibility developers needed. But operational agents needed all of those capabilities together and more. That meant rethinking the foundation. That's why we built the Agent Stack.

[04:41] **Natasha Armbrust:** At the core of the Agent Stack is the Ontology. It gives an agent the same model of work that people use: the objects, relationships, and actions that matter to the workflow. Next is Orchestrator, our durable infrastructure layer, where agents can pause and resume without keeping a VM running, and failures don't mean having to start over. On top of that is Agent Engine, which provides our infrastructure for our agents. Agent Engine backs the new agent primitive. Then there are multiple ways to build agents: the Agent SDK for code and Agent Builder for low-code development. Both publish to the same agent primitive. And Agent Manager is where you find all your agents and observe and monitor them.

[05:32] **Natasha Armbrust:** The key insight behind the Agent Stack is that we model the agent itself as a state machine. That lets us represent not just what the agent does next, but how it waits, recovers, and responds to change. Before we see this in the platform, there are three concepts I want you to remember, as part of our new agent primitive: sessions, context items, events.

[05:58] **Natasha Armbrust:** Agents run in sessions. For our airline, a session is an ongoing rebooking task. It gives the work continuity through time. Context items are strongly typed data within the session. They let you control how information is rendered to the model and presented to each participant, like our airline operator. Events bring new information into the session and move the work forward, like another ground delay arriving while the agent is already working. Together, sessions, context items, and events power the agent primitive: how the work persists, how information is stored and shared, and how the agent responds to change. Remember these because you'll be seeing them again.

[06:46] **Natasha Armbrust:** Last time, we showed you how to build on this foundation with code with the Agent SDK. Today, Agent Builder brings that same foundation to low code. Xin Yi is going to show what that looks like in the platform.

### [06:55-10:10] Demo: Agent Air rebooking app

[07:02] **Xin Yi:** Cool. Can we switch over to my laptop? Thank you. Okay. What you're looking at here is an OSDK app built on top of the Ontology and the agent primitive. I'll walk you through the workflow. We'll show how the agent is built in Agent Builder, and end with some thoughts on why agent configuration matters.

[07:25] **Xin Yi:** So here, we're using the example of an airline, Agent Air. Agent Air is based out of Newark, and, unfortunately, there's been a ground stop and flights are being canceled. We need to rebook passengers, but that's quite a complex task. So passengers in the same bookings need to be rebooked together, like the Patel family here. You also need to make sure that if passengers have connecting flights, [the source skips from 07:47 to 07:56 here]

[07:56] **Xin Yi:** And if there are not enough open seats on flights on the same day and passengers need hotels, reimbursements, meal vouchers, those are appropriately coordinated as well. And finally, things are changing really quickly on the ground. We have ad hoc messages like station bulletins that can flag airports or flights to avoid that might not be in other data sources. In this case, Denver is also going through a ground stop and we probably don't want to reroute passengers through there. It's a lot to consider.

[08:32] **Xin Yi:** But luckily, at Agent Air, we have an agent to help us resolve cancellations. So, we're kicking it off here. And what you see here on the right is a session. Sessions, as Natasha mentioned, are the first part of the agent primitive. You can see that this session view is really customized for this use case. As a user, I can understand very easily with one glance what this agent is doing, the information that it's reading, what it's referencing, and it gives me confidence in the decisions that this agent is making. Now, as a developer, we're able to render this custom UI because context items come strongly typed from the backend. We're not just parsing free text responses from the model, we can actually differentiate between different tool calls, messages, and events.

[09:21] **Xin Yi:** So, let's take a look behind the scenes. This is our same rebooking agent in Agent Manager. Agent Manager is the main entry point for everything about your agent. Natasha will show you more of it later, but for now let's focus on sessions. This is the session that we just started. As it runs, you can see what the default view for a session looks like. You can also click into here and see what these raw context items look like under the hood. Now, this default view is pretty good for something that you get out of the box by default, but if you compare it to the custom view that we were able to reimplement in our app, you can see how much more flexibility a custom frontend and structured context items give you as developers.

### [10:10-18:52] Improving an agent in Agent Builder

[10:10] **Xin Yi:** Now, let's go one level deeper and take a look at how this agent is defined in Agent Builder. So, a lot of these configurations in Agent Builder will feel familiar if you've built with the platform. I have a really basic agent setup here. It was really quick to build, it took me less than 10 minutes, and it works pretty well in a demo, as you saw. But flight rebooking is quite complex, especially at larger airports when there are hundreds of bookings to go through. And the agent can sometimes make silly mistakes like forgetting to read all the documents or tell you it's done before it actually is, and we've all seen this working with LLMs. It's fine for a demo, but not really good enough for production. And so let's talk through a few of these common problems and how we solve them in Agent Builder.

[11:06] **Xin Yi:** So, the first thing you would notice in my system prompt is that I'm trying really hard to get this agent to call this action before it does anything else. You've probably seen similar wording in other system prompts like "MAKE NO MISTAKES" in all caps or ask your agent to like, "Be careful and think harder." And that works sometimes, but it's very inefficient, like you're wasting tokens just asking the model to do something that you know should happen. With Agent Builder, I have a lot more control over the agent loop. And so we configure logic to run before the agent runs, and I can simply find the action, add it, and this also lets me set values deterministically that the agent was originally setting before. Now I'm going to rename this nicely: Create Plan. And so, we're no longer relying on the model to provide the right inputs for actions that we know need to happen. I can now remove the action from the tools that are available to the agent and also remove my very aggressive system prompt. Much better. Now you have more control over the agent loop with fewer tokens.

[12:25] **Xin Yi:** Now, another inefficiency you'll see if I just quickly run this preview here is that the agent will actually start by doing a lot of deterministic reading in SQL. And it's quite deterministic because the agent always needs to load policies and forecasts, and instead of having the agent, you know, figure out Ontology SQL, knowing what filters to apply, I can simply give the agent a deterministic reading tool. And this is really easy with custom tools. And so I'm going to name this Get Current Policies. This tool does not require any inputs, but I do need to look for Policies. And I don't want the agent to just read all of the policies, I actually want to be able to filter on just the policies that are currently relevant. And so it needs to be effective from before the current date, and this is a filter that the agent would have to know how to apply as well or it will risk loading way more data. And then I can print this, sorry, wrong button, as CSV to the agent.

[13:43] **Xin Yi:** And now, a custom tool is important because the shape of tools defines how the agent works. And by doing this, we're guaranteeing that the agent would always read the right set of policies with the right filters every time. Another category of avoidable errors that we've eliminated.

[14:05] **Xin Yi:** Our final problem with this agent is that we're asking the agent to do a bit of mental math. The part of rebooking that's actually agentic is coming up with the rebooking strategy, knowing which flights to prioritize and which airports to avoid, but the work to actually match bookings to flights once you have this strategy is actually deterministic. And so if we can let the agent write an algorithm dynamically based on the current constraints, it would actually not even need to load all of the bookings into context, and it would let this agent solve this problem much faster and at a much higher scale.

[14:47] **Xin Yi:** This is exactly what the code execution tool enables. Your agent can write code and execute it in a secure sandbox. It retains the flexibility of being able to respond to all these different types of requirements, while keeping the quality and correctness of the solution really high. The sandbox also exposes common libraries for analysis, computation, and artifact generation, plus platform APIs for loading data directly from the Ontology. Code execution is widely used in coding agents because it lets models work with data far more efficiently and at a much higher scale. And we're really excited to bring it to operational workflows.

[15:35] **Xin Yi:** Now, if we switch back to slides, in the last couple of minutes, we've taken an agent that works, but is inconsistent, to one where we have much more control over the agent loop because you can configure logic to run before and after the model. We've eliminated a lot of flakiness with custom tools. And the agent is able to run at a much higher scale, more reliably, with code execution.

[16:01] **Xin Yi:** Let's see what this actually looks like in a chart. On this graph, on the y-axis, we have quality. How good is the agent's proposed rebooking solution for Agent Air? Did it cover all the bookings? Did it minimize cost and did it maximize customer satisfaction? And then on the x-axis, we have speed. How fast was the agent at coming up with a solution? Now, this is the agent configuration that we started with, just basic read and write tools. And if we take three different models at three different weights and use them to power the exact same agent configuration, they line up. A heavyweight model like Astra is faster at coming up with a solution because it required fewer turns. And a lighter weight model like Luna, even though it's faster per turn, took way more turns to solve the same problem. So it's slower, and ultimately, also produced a lower quality solution.

[16:56] **Xin Yi:** But now what if we gave the agent more efficient tools like the ones we just talked about: custom tools, running actions and variables, enabling bulk reads and writes? You can see speed and quality improve for all agents. This makes sense. Now, what if we gave the agent an even more advanced tool like code execution? Something interesting happens here. The agents backed by Sol and Astra, both improved again as you would expect since the model is able to offload deterministic calculation to code. But interestingly, the agent backed by the medium-weight model actually did slightly better and ran slightly faster than the agent backed by Astra, a heavyweight model. The code execution sandbox normalized the amount of reasoning it takes to solve this particular problem, and so you can see a medium-weight model, which runs faster, outperform a heavyweight model.

[17:51] **Xin Yi:** Now, I'm not going to claim that code execution is going to magically make all of your use cases better, but in a lot of cases where there is a split between deterministic and non-deterministic components, like rebooking, the takeaway here is that tool adjustments can make these workflows run faster, at higher quality, on cheaper or more specialized models. And this is even more prominent if you consider the cost differences between these models. The size of the bubble here represents the cost of a single session. An Astra session is about 10 times more expensive than Sol. So just by configuring better tools, you'll get a faster and cheaper agent, which really matters at scale when you're running a ton of these sessions a day.

[18:34] **Xin Yi:** So to recap, you've seen how you can configure an agent in Agent Builder, debug sessions in Agent Manager, build custom UI on top of agent sessions in OSDK, and understand how Agent Builder tools can help you run your agents faster, cheaper, and more reliably. With that, I'll hand you back to Natasha, who will show you more of Agent Manager and what you can do with your published agents.

### [19:00-22:37] Agent Manager and an Agent SDK agent

[19:00] **Natasha Armbrust:** Xin Yi showed us how to build an agent. I want to walk through the affordances you get once you have one. We'll pop back over to the demo. So, you get the same views and out-of-the-box debugging tools regardless of how you build. So, Xin Yi showed a low-code agent, so I wanted to show a pro-code one. This agent is defined using the Agent SDK, and, similarly, rebooks passengers based off of cancellations and delays. The agent configuration is done through this `defineAgent` block provided by the Agent SDK. And here, we have our context items and our events, like we mentioned before.

[19:46] **Natasha Armbrust:** And remember, one agent design doesn't fit every workflow. The SDK gives developers the flexibility to define the behavior their workflow needs. And for our rebooking workflow, flights often get delayed. And sometimes delayed again. And again. Some of you might have experienced that coming to Miami. Our agent can't make a rebooking plan and assume that the world will stay still. So, to signal the agent as updates come in, I've defined a custom live update event. In Automate, when a live update comes in, I can either create a new session with my agent, or send an event to an existing session. So this automation is configured to send the live update event to our existing session when a new delay or cancellation arrives.

[20:39] **Natasha Armbrust:** We can see this all come together in Agent Manager. I'll go to a previous session that I ran in the debug view. And on the timeline, we can see the internal events that move the agent forward, as well as our external event. This live update here comes in multiple times as the agent is operating. And if I wanted to simulate what the session looked like before and after this update, I can view historical snapshots and go back in time. You get all of this out-of-the-box UI for free once you have an agent. And you're empowered to build your own views on top of the agent primitive using the Agent Engine APIs.

[21:25] **Natasha Armbrust:** So now we see a session and we've seen one of the events come in. I'm going to simulate sending an event directly to the agent in Agent Manager. So I'll just take the payload here of this previous live update. So with the Agent SDK, I can control exactly how the event is presented to the agent as it's doing work. In this case, we load our event and render it to the agent. It gets rendered into the session as a custom context item. And this event will wake our agent back up. So we can see it here on the timeline. And in this case, the agent already processed this update. It was the same live update that the agent got before. And we can see it recognizes and explains that the rebooking plan doesn't need to change.

[22:22] **Natasha Armbrust:** So remember our second lesson, that trust is often the biggest bottleneck. Here we can inspect what information the agent received and how it responded. We can test behavior and inspect the results all in the same place because it's backed by the agent primitive. And these UIs exist for pro and low-code.

### [22:37-23:41] Integrations and adapters for existing SDKs

[22:42] **Natasha Armbrust:** And we know we've shown the Automate integration, and you also get integrations for Workshop, OSDK, alongside debugging and observability views in Agent Manager and more. And we know that many of you have built agents with existing SDKs, and we want to make it easy to bring them into the agent primitive and get the same benefits. So we're publishing out-of-the-box adapters for common SDKs.

[23:07] **Natasha Armbrust:** This is a ... agent [the source text is incomplete between 23:07 and 23:16]. And it has custom context items and events. It runs in sessions and shows up in Agent Manager, just like the agents built with our Agent SDK or Agent Builder. We know one agent design doesn't fit every workflow, so you have the flexibility in how you build while getting a shared view of your agent and integration points across the platform.

### [23:41-25:20] Recap and closing

[23:41] **Natasha Armbrust:** Let's come back to the question we started with, which is what does it take to make an agent work in production? If we return to our five lessons, we can see how what we've shown addresses each one. Our rebooking agent runs in sessions that last forever, which means it can keep working over time and respond when a new flight is canceled. Sessions composed of strongly typed context items let us build rich UIs for operational users to understand what the agent did and build trust in the work. Orchestrator provides durable infrastructure that lets our agent recover from failures, so a failed call doesn't mean an abandoned task. The Agent SDK gives us the flexibility to build different kinds of agents, and Agent Builder makes those capabilities accessible through low code, so the workflow can shape the agent.

[24:33] **Natasha Armbrust:** The record of what happened, the timeline we saw on Agent Manager, gives us the evidence to understand failures, create feedback loops, and improve the agent so it doesn't repeat the same mistakes. Our next talk will show how we actually do that.

[24:50] **Natasha Armbrust:** Everything that we built has made me optimistic about the future. As we roll out the Agent Stack with our customers, we're already seeing what becomes possible: an agent advocating for a patient throughout their hospital stay, reducing costs for the airline, and improving the passenger experience. That opportunity comes with responsibility. It also gives us a chance to move beyond today's tradeoffs. That's what excites me about the Agent Stack and what we're looking forward to building with you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Products launched | Agent Builder and Agent Manager | 00:10 |
| Production lessons | five | 00:10 |
| Core agent concepts | three: sessions, context items, events | 05:32 |
| Basic Agent Builder agent build time | less than 10 minutes | 10:10 |
| Model weights compared | Astra (heavy), Sol (medium), Luna (light) | 16:01 |
| Relative session cost | Astra about 10 times Sol | 17:51 |
| Result with code execution | medium-weight model slightly better and faster than heavyweight Astra | 16:56 |
| Demo airline / hub | Agent Air, Newark ground stop; Denver also in ground stop | 07:25 |
| Integrations named | Automate, Workshop, OSDK | 22:42 |
| Adapters | out-of-the-box adapters for common existing SDKs | 22:42 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:06 | Sinnie / Syni / Xin Yi | Xin Yi [?] | medium | Natasha says "Xin Yi" at 19:00 and 22:22; spelling not confirmed |
| 00:10 | Agent SDK (pro-code agent SDK) | Agent SDK | high | Consistent product name |
| 04:01 | AIP Logic let us run AI work to fi- workflows interactively, or, sorry, headlessly | AIP Logic let us run AI workflows headlessly | medium | Speaker self-corrected |
| 04:41 | the ontology | the Ontology | high | Canonical name |
| 04:41 | where can pause and resume | where agents can pause and resume | medium | Dropped word |
| 12:25 | ontology SQL | Ontology SQL | high | Canonical name |
| 16:07 | Asian Air | Agent Air | high | Demo airline named Agent Air elsewhere |
| 16:37 | faster at turning | faster per turn | medium | Context: lighter model takes more but quicker turns |
| 19:16 | show um a | show a pro-code one | low | Source text cut off; inferred from "Xin Yi showed a low-code agent" and "these UIs exist for pro and low-code" |
