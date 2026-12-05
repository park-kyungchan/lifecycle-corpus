---
event: devcon6
index: 4
video_id: mDGjptFvePY
title: "Product Launch: Agent Engine | DevCon 6"
url: https://www.youtube.com/watch?v=mDGjptFvePY
duration: 19:50
session_type: product-launch
speakers:
  - name: Natasha Armbrust
products: [Agent Engine, Agent SDK, Orchestrator, Agent Builder, Agent Manager, AI FDE, AIP Analyst, Ontology, Palantir]
organizations: [Claude Code]
summary: Natasha Armbrust introduces Agent Engine, the API and runtime layer that hosts agent primitives, and the Agent SDK built on top of it, running on Orchestrator. She explains design lessons: agents come in many shapes, the real world is asynchronous and concurrent, and every participant needs a different view. Using a patient discharge demo she introduces three primitives (context items, events, effects) that form a distributed state machine, adds nurse approval, a typed UI and invalidation when a new lab result arrives. The Agent SDK is in beta at DevCon, with Agent Builder and a management application coming.
keywords: [agent engine, agent sdk, context items, events, effects, state machine, orchestrator, human-in-the-loop, multiplayer agents, patient discharge, ontology, agent builder, agent stack]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-04-mDGjptFvePY.md
corrections: 8
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Agent Engine | DevCon 6

## TL;DR
- Agent Engine is the API and runtime layer that hosts and runs agent primitives; the Agent SDK helps build agents on top of it, and all SDK agents run on Orchestrator.
- Design lessons: agents are not one shape, the real world is asynchronous and concurrent, and each participant needs a different rendering of the agent.
- Agent Engine is built on three primitives: context items (strongly typed state), events (mutate context items) and effects (asynchronous work that dispatches new events). Together they form a distributed state machine.
- A demo moves the discharge action into a pending-discharge context item (pending, approved, denied, invalidated) requiring nurse approval, and a new lab result event invalidates the decision and reruns the agent loop.
- A beta of the Agent SDK is available at DevCon, with a canary session; the primitives are coming to the low-code Agent Builder and a new application for managing agents.

## Outline
1. [00:00-01:10] Introduction and the Agent Stack
2. [01:10-05:40] Lessons learned at the agent design layer
   2.1 [01:21-02:00] Agents are not one shape
   2.2 [02:00-03:09] The real world is asynchronous, concurrent and multi-participant
   2.3 [03:09-04:40] Example: build functionality in AI FDE as a state machine
   2.4 [04:40-05:40] Multiplayer requirements and mission-critical stakes
3. [05:40-11:39] Demo 1 and primitives
   3.1 [05:56-07:22] Agent SDK basic agent
   3.2 [07:22-09:00] Running the first agent and what is missing
   3.3 [09:00-11:39] Agent Engine primitives: context items, events, effects
4. [11:39-18:13] Demo 2: approval, typed rendering, incoming data
   4.1 [11:50-14:01] Approval context item
   4.2 [14:01-15:49] Durable pending state and typed rendering
   4.3 [15:49-18:13] Lab result invalidates the decision
5. [18:13-19:50] Recap and what is coming

## Transcript

### [00:00-01:10] Introduction and the Agent Stack
[00:00] **Natasha Armbrust:** Hi, everyone. Thanks for being here today. Pretty cool talks that we just saw. Orchestrator, our durability layer for agents. What I want to do in this talk is give an update on where we're going with agents, and a preview of what's coming. We've learned from you and others in the field, and we're building a full agent stack to solve the real problems we've seen when making agents in production. The stack is built on top of the Ontology stack that we know and love. You'll see the lower layers in this talk, and some teasers of what's to come. You just saw Orchestrator for durability for agent loops. I'm going to talk about our new Agent Engine and our new Agent SDK. Agent Engine is the API and runtime layer that hosts and runs our agent primitives. And the Agent SDK helps you easily build agents that run on top.

### [01:10-05:40] Lessons learned at the agent design layer
[01:10] **Natasha Armbrust:** Before we go into Agent Engine and the Agent SDK, I want to take a step back and talk about the lessons that we learned that led to this agent stack. John [?] talked about lessons we learned at the infrastructure layer, but I want to talk about lessons we learned at the agent design layer. One of the big lessons we've learned is that agents aren't one shape. We've built task agents, copilots. We've built simple agents, autonomous agents, interactive agents, AI FDE, AIP Analyst. We've built agents that aren't interactive at all, and just about everything in between. And we learned that any framework needs to give developers ways to build all of these agents.

[02:00] **Natasha Armbrust:** We've also learned that agents act on the world and vice versa. And the real world is asynchronous. In the real world, a reply isn't just when I spin up my laptop. An agent could be waiting on a nurse, a lab result, a build system, each of which could take a week or more to come back. And the world operates concurrently. A user could be working with an agent while an email comes in, or two emails come in at once. You have race conditions. And so, the real world starts to look much more like a distributed system. Many agents and many humans. And every participant in the system needs a different view: the nurse responding to the patient discharge, the hospital admin making sure patient discharges have been done correctly for the day, maybe another model providing a feedback loop on the agent response chain. You can't build trust without properly rendering the agent to each participant involved.

[03:09] **Natasha Armbrust:** Let's take an example that Ankit mentioned earlier, and I want to go into more detail about one of the functionalities we've built within AI FDE. This is the build functionality within AI FDE. As a user, I have the ability to spin up builds in AI FDE. Builds are long-running jobs. They have a status associated with them, so they can be started, running, canceled, failed. Because they're long-running jobs, they can take minutes or hours. So, when I'm in AI FDE, I want the ability to skip the results of my build and let the session continue. But when those results come in, I want to be updated that they've come in, and I want my agent to properly respond to those results. And if another user canceled the build in a different UI, then my agent should also reflect those updates. These are just some of the requirements of this functionality.

[04:09] **Natasha Armbrust:** As Ankit showed before, what this actually looks like is more of a state machine. This is a simplified version where we have states that transition to other states, and rich human-in-the-loop interactions. As we start to stress test our agents against the requirements in the real world, it looks much harder to solve our problems with a simple while loop wrapping simple tool calls. Because what we actually have is agents that need to be multiplayer. They need to handle race conditions and incoming signals, and they have to have maximal flexibility and be renderable to all participants. This is not an easy list.

[04:58] **Natasha Armbrust:** You may think that I'm laying on the requirements here, taking a bit of strategy credit because this is what we've built, but I'd argue that you've seen this before. In Claude Code, if the terminal dies while the agent is working, you lose all your subagents' work. This might be slightly annoying or costly in Claude Code, but in a different context, it can have mission-critical implications. On the battlefield, you need to know you're doing the right thing. And so, in the environments and stakes we operate at, we have to be able to provide these requirements to our agents. We've built our Agent Stack to solve the problems we've seen in the field.

### [05:40-11:39] Demo 1 and primitives
[05:45] **Natasha Armbrust:** I want to go into a demo to show how this looks in practice, because I think that's the best way to see what we've built here. I'm going to be building on John's [?] example of discharging patients. So, our agent has the ability to discharge patients, and I'm going to be showing the Agent SDK. The Agent SDK makes it extremely simple to define complex agents. This is using the SDK, which is available here as a beta at DevCon, and we have a canary session later, so I'm very excited to see what you all build.

[06:25] **Natasha Armbrust:** The Agent SDK makes simple things simple. I can define a model and a system prompt. In this agent, I have three tools associated with it: looking up patients, getting their lab results, and discharging the patient. Let's look at the discharge patient tool. Also quite simple: name, description, input schema, and then an async execute function, and this calls our discharge patient helper, which discharges the patient and then tells the model that we've discharged the patient. Under the hood, the patients are Ontology objects, and this is just running an action to turn a boolean field on the patient object from is_discharge false to true. This is simplified for the purpose of this DevCon demo. You can imagine in the real world there's a lot more complexity, and we're going to add some of that complexity here in a second.

[07:22] **Natasha Armbrust:** But I want to start by running this agent and showing what it looks like. I've got my discharge patient portal here, and I'll take my first patient, Aisha Patel, and I'll determine her discharge status by running my agent. We can see we have a list of system prompt, user messages and assistant messages. These are actually typed as context items. I'll get back to that in a second to explain why that is important. If I scroll down, we have the patient has been discharged successfully, and we've executed the tool call, discharge_patient. And if we go up, we see that our patient has been discharged by the discharge agent. This is great, our agent runs, but there's a lot that's missing in this agent. One thing, this UI is terrible. We probably want a better UI on top of this agent. We'd also want a nurse approving the agent's results. We don't want the agent just discharging patients. Nobody signed off on that. To render the agent to the nurse, we also need to render it in a format that is valuable for the nurse to see the results that might be relevant to the agent's decision. And we need to make sure that our agent responds to any incoming decision or data. So, if new lab results come in, our agent needs to be able to reflect on that and update its decision. You can see the list of requirements starts to expand as we stress test our agents against the real world.

[09:00] **Natasha Armbrust:** What I want to do is talk through how we can easily add a few lines of code to make our agent handle this type of complexity. Before we do that, I want to talk about the primitives that Agent Engine offers, because it's important to understand those to understand how we can build the requirements into this agent. If we can go back to the slides? Great. You saw how Orchestrator provided durability. On top of Orchestrator, we built Agent Engine, which handles our agent primitives, and then the Agent SDK on top, which makes it extremely easy to define agents, which you just saw. You can start high with the code I showed, but you can always escape-hatch down to build on top of the Agent Engine API layer. What makes the SDK and APIs powerful is that they are built on three primitives: context items, events, and effects. An agent session is composed of context items. These are strongly typed data defined by you, the developer of the agent. Context items mutate through events, and they hold their own strongly typed state. Events return effects, which can run asynchronously and dispatch new events. So, it's how the agent gets connected to the outside world. If we put these three primitives together, what we have is an agent loop. New events come into your agent, and these go into the event queue. Events are processed through handlers that you define. Those handlers can return mutations and effects. Mutations update state, both context item state and session state. Effects are asynchronous, so they reach out to the real world, like a model provider API, and they come back as more dispatched events. By stitching these three primitives together, we get an extremely powerful agent loop that under the hood is a distributed state machine.

### [11:39-18:13] Demo 2: approval, typed rendering, incoming data
[11:39] **Natasha Armbrust:** Let's go back to the demo and fix our agent here.

[11:50] **Natasha Armbrust:** I've built a second agent, this patient discharge approval agent. This looks quite similar to the agent we just saw. It has a model and system prompt, but it also has some custom context items, and some event handlers for those context items, and the same three tools as before. Let's start by looking at our discharge patient tool, because this is the tool we want to update to require a nurse approval. It looks quite similar to how we had it before, but instead of returning just a string literal and executing the discharge within the actual tool, we return this pending discharge context item. If we jump into this context item, it holds strongly typed state. The state schema has both the patient ID and an approval status. It can be pending, approved, denied, or invalidated. When I create this context item, it gets created in the pending state. This context item mutates its own state through events, and these are events that I'm writing in code. I can submit a discharge approval event, and this event has an approval state associated with it, and I update the context item state by returning a mutation, which is approved or denied. If the nurse has approved the discharge decision, so I have this event coming in with the approval status as approved, we then return an effect, which is this perform discharge effect. That effect is handled here, where we call the same discharge patient helper, which calls the action in the Ontology. What we've done is move the discharge patient effect from the tool call into this context item state, which allows us to durably hold this pending state in our agent.

[14:01] **Natasha Armbrust:** I want to show what that looks like by running a new version of this agent. We've also built a UI on top of the context items, so it doesn't look as bad as it looked before. Oh sorry, I ran it on Aisha. Run it on David Park. We see the lab results. The lab results look good, there's nothing concerning, and so our agent says that we should discharge this patient. I also want to show that if I refresh this page, that discharge approval state stays there. We have this pending. It's durable. And if we look at the raw results, which we saw before, this is held in the agent session as this pending discharge context item, which we saw in the code.

[15:05] **Natasha Armbrust:** To show how powerful context items are, they let us render our front end to the nurse in the way that you see here, where the lab results are shown in a user-friendly way. If I look at the lab results in the agent session, instead of before, which is just printing them to the LLM, I now have them as strongly typed state, so I can render them properly on the front end instead of regex parsing them. And you can see in demo one, if we go to Aisha, her lab results are stored as, basically, a blob.

[15:49] **Natasha Armbrust:** The last thing I want to show is one of the additional requirements that we had, which is that our agent needs to be able to handle incoming data. If a new lab result comes in, my agent needs to be able to update to reflect that new data. I'll go to our lab console UI, and I'll upload a new lab result for David. This is a COVID positive test result. You can see my hands aren't on the keys, my agent's on the left, the lab results on the right. Pay attention to the agent state. I intentionally made this a long PDF to OCR, so that we'd have suspense. Maybe too long. Okay, there we go. Our lab result came in, our patient was reassessed and the agent said, "This lab result is concerning. This patient has COVID. We should not discharge this patient."

[17:04] **Natasha Armbrust:** How did that happen in the agent? When we uploaded the lab result in our lab console UI, we sent an event to this agent: a new lab result event. This came in to our agent as an event that I've typed here, got handled through our agent handler, which then dispatched an invalidate discharge event, and that got handled in our context item state to set the context item state to invalidated, which rendered to our LLM that the discharge decision is stale and you need to reassess, and that reran the agent loop. The LLM got more results and decided not to discharge the patient. So it wasn't that many lines of code to add the complexity that we require for an agent that is actually discharging patients.

### [18:13-19:50] Recap and what is coming
[18:13] **Natasha Armbrust:** To recap, what I showed here today was the lower levels of our agent stack. We have an Agent SDK that makes it extremely easy to define complex agents. And we've also expressed low-level primitives with Agent Engine to build agents of any shape. All agents built on the SDK run on top of Orchestrator, our durable infrastructure layer. So you can get all of the benefits that John [?] mentioned. You'll be able to use a beta version of the Agent SDK at DevCon, and we have a canary session walking through how to get started. I'm really excited to see what you build.

[18:54] **Natasha Armbrust:** But as I said at the start, this is just the beginning of the agent stack. The primitives powering our pro-code Agent SDK are coming to our new low-code Agent Builder. This will make it extremely easy for anyone in your organization to define complex agents. And on top of that, we also have a new application called [source text missing]

[19:30] **Natasha Armbrust:** This app will be your common pane of glass across the agents in your enterprise. And with that, I'd like to hand it back over to Ankit to talk through how we're adding observability into every layer of this stack.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Agent Engine | API and runtime layer hosting agent primitives | 00:51 |
| Agent SDK status | beta available at DevCon, canary session scheduled | 06:14 |
| Agent Engine primitives | context items, events, effects | 10:00 |
| Underlying model | agent loop is a distributed state machine | 11:30 |
| Pending discharge approval states | pending, approved, denied, invalidated | 12:49 |
| Demo patients | Aisha Patel, David Park | 07:29 |
| Pro-code to low-code | primitives coming to Agent Builder | 18:59 |
| Management application | new app as a common pane of glass across enterprise agents (name missing in source) | 19:30 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:00 | Haley | Natasha Armbrust | medium | one speaker per file; the later segment label names Natasha Armbrust and the talk is continuous |
| 00:51 | agent engine | Agent Engine | high | canonical name |
| 01:21 | John | John [?] | low | speaker refers to the previous Orchestrator speaker, labeled Dan Becker in the sibling file; kept raw |
| 01:36 | AI FDE, AIP Analysts | AI FDE, AIP Analyst | high | canonical names |
| 02:00 | agents act with the world | agents act on the world | medium | likely mishearing |
| 06:25 | Agent SDK | Agent SDK | high | canonical name |
| 19:17 | new application called (cut off) | gap noted | low | source text missing between 19:17 and 19:30 |
| 07:40-11:40 | overlapping segment | merged with 03:50, 11:30 and 15:20 overlaps | high | duplicate overlap removed, one copy kept |
