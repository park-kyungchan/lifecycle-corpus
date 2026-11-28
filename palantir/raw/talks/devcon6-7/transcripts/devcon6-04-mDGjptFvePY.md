# Product Launch: Agent Engine | DevCon 6

- **Event**: `devcon6` (#4)
- **URL**: https://www.youtube.com/watch?v=mDGjptFvePY
- **Duration**: `19:50` (`1190`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=6`, `input_tokens=113254`, `output_tokens=5206`)

---

Here is a complete, verbatim transcript of the speech in the provided video segment, along with timestamps and speaker identification:

[00:00] **Haley:** Hi, everyone. Uh, thanks for being here today. Pretty, uh, cool talks that we just saw. Orchestrator for our durability lay- layer for agents. [00:13] And what I want to do in this talk is, um, give an update on where we're going with agents, and a preview of what's coming. [00:23] So, we've learned from you and others in the field, and we're buil- building a full agent stack to solve the real problems we've seen when making agents in production. [00:34] The stack is built on top of the ontology stack that we know and love. [00:39] So, you'll see the lower layers in this talk, and some teasers of what's to come. [00:46] So, you just saw orchestrator for durability for agent loops. [00:51] And I'm going to talk about our new agent engine and our new Agent SDK. [00:56] Agent engine is the API and run-time layer that hosts and runs our agent primitives. [01:03] And the Agent SDK helps you easily build agents that run on top. [01:10] Uh, before we go into the agent engine and Agent SDK, I want to take a step back and talk about the lessons that we learned that led to this agent stack. [01:21] John talked about lessons we learned at the infrastructure layer, but I want to talk about lessons we learned at the agent design layer. [01:29] One of the big lessons we've learned is that agents aren't one shape. We've built task agents, copilots. [01:36] We've built simple agents, autonomous agents, interactive agents, AI FDE, AIP Analysts. [01:43] We've built agents that aren't interactive at all, and just about everything in between. [01:50] And we learned that any framework needs to handle providing developers ways to build all of these agents. [02:00] We've also learned that agents act with the world and vice versa. [02:06] And the real world is asynchronous. And so, in the real world, a reply [02:12] um isn't just when I spin up my laptop. An agent could be waiting on a nurse, a lab result, a build system, [02:20] each of which could take a week or more to come back. [02:26] And the world operates concurrently. A user could be working with an agent while an email comes in, or two emails come in at once. [02:34] You have race conditions. And so, the real world starts to look much more like a distributed system. Many agents and many humans. [02:44] And every participant in the system needs a different view. The nurse responding to the patient discharge. [02:51] The hospital admin making sure patient discharges have been done correctly for the day. [02:57] Maybe another model providing a feedback loop on the agent response chain. [03:03] You can't build trust without properly rendering the agent to each participant involved. [03:09] So, let's take an example that Ankit mentioned earlier, and I want to- to go into more detail about one of the [03:17] the functionalities we've built within AI FDE. This is the build functionality within AI FDE. [03:25] And so, as a user, I have the ability to spin up builds in AI FDE. Builds are long-running jobs. They have a status associated with them as such, so they can be started, running, canceled, failed. [03:37] Um, but because they're long-running jobs, they can take minutes or hours. So, when I'm in AI FDE, I want the ability to be able to skip [03:45] the results of my build and let the session continue. [03:49] But when those results come in, I want to be updated that they've come in, and I want my agent to properly respond to those results. [03:58] Um, but if another user canceled
[03:50] **Speaker 1:** in, I want to be updated that they've come in and I want my agent to properly respond to those results.  
[03:57] Um, but if another user canceled the build in a different UI, then my agent should also reflect those updates. And these are just some of the requirements of this functionality.  
[04:09] And as Ankit showed before, what this actually looks like is more of a state machine.  
[04:16] And this is a simplified version where we have states that transition to other states, and rich human-in-the-loop interactions.  
[04:26] And so, you can see as we start to stress test our agents against the requirements in the real world, it looks much harder to solve our problems with a simple while loop, wrapping simple tool calls.  
[04:40] Because what we actually have is agents that need to be multiplayer.  
[04:44] They need to handle race conditions, and incoming signals,  
[04:49] and they have to have maximal flexibility and be renderable to all participants.  
[04:54] This is not an easy list.  
[04:58] And you may think that I'm laying on the requirements here, taking a bit of a strategy credit because this is what we've built,  
[05:06] um but I'd argue that you've seen this before.  
[05:10] In Claude Code, if the terminal dies while the agent is working, you lose all your subagents' work.  
[05:16] So, this might be slightly annoying or costly in Claude Code, but in a different context, it can have mission-critical implications.  
[05:26] On the battlefield, you need to know you're doing the right thing.  
[05:30] And so, in the environments and stakes we operate at,  
[05:34] we have to be able to provide these requirements to our agents.  
[05:40] And so, we've built our Agent Stack to solve the problems we've seen in the field.  
[05:45] I want to go into a demo to show actually how this looks in practice, cuz I think that's the best way to actually,  
[05:52] uh, see what we've built here.  
[05:56] So, I'm going to be building on John's example of discharge patient- discharging patients. So, our agent has the ability to discharge patients,  
[06:06] um, and I'm going to be showing the Agent SDK. So, the Agent SDK makes it extremely simple defining complex agents.  
[06:14] Uh, this is using the SDK, which is actually available here as a beta at DevCon, and we have a canary session later, so I'm very excited to see what you all build.  
[06:25] Um, and so the Agent SDK makes a simple things simple. I can define a model, system prompt. In this agent, I have three tools associated with it: looking up patients, getting their lab results, and then discharging the patient.  
[06:39] Let's look at the discharge patient tool.  
[06:41] Also quite simple: uh name, description, input schema, and then an async execute function, and this calls our discharge patient helper, which actually discharges the patient  
[06:52] and then tells the model that we've discharged the patient. Under the hood, these, uh the patients are ontology objects, and this is just running an action to tur- uh to uh turn a boolean field on the patient object from  
[07:07] `is_discharge` false to true.  
[07:09] This is simplified for the purpose of this DevCon demo. You can imagine in in, um,  
[07:16] in the real world there's a lot more complexity, and we're actually going to add some of that complexity here in a second.  
[07:22] But I want to start by just running this agent and showing what it looks like. So, I've got my discharge patient portal here,  
[07:29] and I'll take my first patient, Aisha Patel,  
[07:33] and I'll determine her discharge status by running my agent.  
[07:38] So, we can see we have, um, a list of system prompt, user messages, assistant messages, these are actually typed as context items.  
[07:47] I'll get back to that in a second,

<!-- segment 07:40-11:40 (untrimmed overlap) -->
Here is the verbatim transcript of the speech in the specified video segment:

[07:40] **Speaker 1:** have, um, a list of system prompt, user messages, assistant me- messages. These are actually typed as context items. I'll get back to that in a second here of why that's important. But, if I scroll down, we have the patient's been discharged successfully, and we've actually executed the tool call, "discharge_patient". And if we go up, we see that our patient's been discharged by discharge agent. Um, and, so, this is great. Our agent runs, but there's a lot that's missing in this agent. Um, one thing, this UI is terrible. Uh, we probably want, uh, a better UI on top of on top of of this agent. And we'd also want a nurse approving the agent's results. We don't want any a the patient, er sorry, the agent just discharging patients. Nobody signed off on that. Um, and to render the agent to the nurse, we also need to be able to render it in a format that is valuable for the nurse to be able to see the results that that might be relevant to the agent's decision. And, also, we need to make sure that our agent responds to any incoming decision or data coming in. So, if new lab results come in, our agent needs to be able to reflect upon that and update its decision. So, you can see the list of requirements starts to expand as we start to stress test our agents against the real world. So, what I want to do is actually talk through how we can easily add on a few lines of code to make our agent handle this type of complexity. Before we do that, though, I want to talk about the primitives that the agent engine offers, because I think it's important to understand those, to understand how we can build, um, the requirements into this agent. So, the agent engine is built is is our lower layer, and it provides the APIs for building flexible agent. If we can go back to the slides? Great. Um, so, you saw how orchestrator provided durability. On top of orchestrator, we built agent engine, which handles our agent primitives, um, and then the agent SDK on top, which makes it extremely easy to define agents, which you just saw here. You can start high with the code I showed, but you can always escape hatch down, um, to build in to build in on top of the agent engine API layer. So, what makes the SDK and APIs powerful is built on these three primitives: context items, events, and effects. So, a session an agent session is composed of context items. These are strongly typed data defined by you, the developer of the agent. Context items mutate through events, and they're actually they hold their own state, their own strongly typed state. Events return effects, which can accu- asynchronously run and dispatch new events. So, it's how the agents gets connected to the outside world. If we put these three primitives together, what we actually have is an agent loop. New events come into your agent, and these go into the event queue. Events are process processed through handlers that you define. Those handlers can return mutations and effects. Mutations update state, both context items state and session state. Effects are asynchronous, so they reach out to the real world, like a model provider API, um, and they come back as more dispatched events. And by stitching these three primitives together, we actually get an extremely powerful agent loop that under the hood is a distributed state machine. So,
[11:30] **Natasha Armbrust:** these three primitives together, we actually get an extremely powerful agent loop that under the hood is a distributed state machine.  
[11:39] So let's go back to the demo and let's fix our agent here.  
[11:43] [silence]  
[11:50] Okay, so I've built a second agent, this patient discharge approval agent.  
[11:56] This looks quite similar to the agent we just saw. It has a model and system prompt, um but it also has uh some some context items that I that I mentioned before, so some custom context items,  
[12:09] and some event handlers for those context items, and the same three tools I have before.  
[12:16] So let's start by looking at our discharge patient tool because this is the tool we actually want to update and require a nurse approval now.  
[12:24] So it looks quite similar to how we had it before, but instead of returning just the string literal and executing the discharge patient within the actual tool, we return this pending discharge context item.  
[12:38] If we jump into this context item, this holds strongly typed state.  
[12:43] So the state schema that I have is both the patient ID and this approval status.  
[12:49] It can be pending, approved, denied, and invalidated.  
[12:53] And when I create this context item, it gets created in the pending state.  
[12:58] So this context item mutates it own its own state through events, and these are events that I'm I'm writing in code.  
[13:06] And so, I can submit a discharge approval event, and this event has an approval state associated with it,  
[13:13] and I update the context item state through returning a mutation, which is approved or denied.  
[13:22] And you'll see that if I've approved the if the nurse has approved the uh discharge decision, and so I have this event coming in with the approval status as approved,  
[13:32] we actually then return an effect, which is this perform discharge effect.  
[13:37] And that effect is handled here, where we call the same discharge patient helper, which calls the action in the ontology.  
[13:46] And so,  
[13:47] what we've actually done is we've moved the discharge patient effect from the tool call into this context item state,  
[13:56] which allows us to durably hold this pending state in our agent.  
[14:01] I want to show what that actually looks like by running a new version of this agent.  
[14:08] And if we run this  
[14:10] agent,  
[14:12] um we've also built a UI on top of these on top of the context items, so it doesn't look um  
[14:21] as bad as it looked before. Oh sorry, ran it on Aisha.  
[14:26] Run it on David Park.  
[14:29] And we see the lab results. The lab results look good. Um there's nothing concerning, and so, our agent says that we should uh discharge this patient.  
[14:40] I also want to show that if I refresh this page, that discharge a pa- um discharge approval state stays there.  
[14:50] So we have this pending. It's durable.  
[14:53] And if we look at the raw results, which we saw before, this is actually held in the agent session as this pending discharge context item,  
[15:03] which we saw in the code.  
[15:05] And to show how powerful context items are, it actually re- lets us render our front end to the to the nurse in um the way that you see here, where the lab results are shown in a user-friendly way  
[15:18] because if I look at the lab results in the agent session, instead of before, which is just printing them to the LLM, I now have them as strongly typed state, so I can run
[15:20] **Natasha Armbrust:** ...agent session  
[15:21] instead of before,  
[15:23] which is just printing them to the LLM,  
[15:26] I now have them as  
[15:27] strongly typed state, so I can render them properly on  
[15:31] on the front end, instead of just regex parsing them on the front end.  
[15:37] And you can see in in in the demo one, if we go to Aisha, her lab results are  
[15:43] are stored as, basically, uh a a blob.  
[15:49] So, the last thing I want to show is one of the additional requirements that we had, which is our agent needs to be able to handle incoming data. So if a new lab results comes in, my agent needs to be able to update to reflect that new data.  
[16:05] And so, I'll go to our lab approval UI—  
[16:09] or sorry, lab console UI, and I'll upload a new lab result for David.  
[16:19] And this is a a COVID  
[16:23] positive test result.  
[16:25] Uh you can see my hands aren't on the keys, my agent's on the left,  
[16:28] uh the lab results on the right. Pay attention to the agent state.  
[16:35] And I intentionally made this a a long PDF to OCR, <laughter> <chuckle> so that </laughter> </chuckle>  
[16:40] we'd have suspense.  
[16:47] Maybe too long. <laughter> <snicker> <chuckle> </laughter> </snicker> </chuckle>  
[16:51] Okay, there we go.  
[16:54] Our lab result came in, our patient reassessed and said,  
[16:59] "This lab result is concerning. This patient has COVID. We should not discharge this patient."  
[17:04] How did that actually happen in in the agent? Well,  
[17:09] what we did is, when we uploaded the lab result in our lab console UI,  
[17:14] we sent an event to this agent. We sent a new lab result event.  
[17:18] This came in  
[17:20] to our agent as an event that I've typed here,  
[17:24] that submit approv— sorry, new lab result event ca- came in,  
[17:28] got handilered through our agent handler, which then in- dischar— or dispatched an invalidate discharge event,  
[17:35] and that got handled in our context item state  
[17:39] to set the context item state to invalidated,  
[17:43] which rendered to our LLM that the lab dis- the discharge decision is stale, and you need to reassess,  
[17:50] and that reran the agent loop. The LLM got more results and decided not to discharge the patient.  
[17:57] So it wasn't that many lines of code in order to add those the complexity that we actually require for uh an agent like this that's actually discharging patients.  
[18:13] So to recap, what I showed here today  
[18:17] was the lower levels of our agent stack.  
[18:19] We have an Agent SDK that makes it extremely easy to define complex agents.  
[18:25] And we've also expressed low-level primitives with the Agent Engine to build agents of any shape.  
[18:31] All agents built on the SDK run on top of Orchestrator, our durable infrastructure layer.  
[18:38] So you can get all of the benefits that John mentioned.  
[18:42] You'll be able to use a beta version of the Agent SDK at DevCon, and we have a canary session walking through how to get started.  
[18:50] I'm really excited to see what you guys build.  
[18:54] But as I said at the start,  
[18:56] this is just the beginning of the agent stack.  
[18:59] The primitives primitives powering our pro-code Agent SDK are coming to our new low-code Agent Builder.  
[19:06] This will make it extremely easy for anyone in your organization to define complex agents.  
[19:14] And,  
[19:16] on top of that,  
[19:17] we also have a new application called
- **[19:30] Speaker:** This app will be your common pane of glass across the agents in your enterprise.
- **[19:40] Speaker:** And with that, um I'd like to hand it back over to to Ankit to talk through how we're adding observability into every layer of this stack.
