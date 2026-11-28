# Agent Stack | DevCon 7 — Transcript

- **Video**: `https://youtu.be/ZZEv9ZwtVXw` ("Agent Stack | DevCon 7", Palantir Tech)
- **Speakers**: Natasha Armbrust (Group Lead, Palantir), Sydney (Group Lead, Palantir)
- **Source**: User-provided YouTube English auto-captions (cleaned for punctuation, paragraphing, speaker attribution, and obvious ASR transcription errors such as `Palunteer` -> `Palantir`, `Ciney`/`Cine` -> `Sydney`, `Armbbruss` -> `Armbrust`, `agent error` -> `Agent Air`, `Soul` -> `Sol`, `Astro` -> `Astra`).

---

## 1. Introduction & The Production Question (`0:00`–`0:59`)

**[0:00] Natasha Armbrust:**  
This is our presentation on the Agent Stack. I'm Natasha Armbrust, a group lead here at Palantir.

**[0:06] Sydney:**  
And I'm Sydney, also a group lead at Palantir.

**[0:10] Natasha Armbrust:**  
At last DevCon, we introduced the Agent Stack in our pro-code Agent SDK, built from what we learned deploying agents into production alongside our customers—many of you in this very room. We dove into Orchestrator, Agent Engine, and the Agent SDK. And at the end, I teased two new products: Agent Manager and Agent Builder. Well, today they're here, and I'm excited to launch both.

We'll walk through how the Agent Stack models agents, build an agent with Agent Builder, and see all the capabilities you get once you have an agent. But first, I want to go back to basics. The Agent Stack was built around a simple question:

What does it take to make an agent work in production?

---

## 2. Why Simple Agent Loops Break in Operations (`1:02`–`2:06`)

**[1:02] Natasha Armbrust:**  
To figure this out, let's look at a simple version of an agent. This agent rebooks passengers onto new flights after cancellations and ground delays. We'll use this workflow throughout the presentation. It's a good proxy for any workflow with changing conditions, multiple participants, and systems that need to coordinate.

This agent is built using an open-source SDK. It's basically a model with tools in a `while` loop. And this might be what you'd start off with if you're trying to build an agent.

But what if a tool call fails? What if another ground delay comes in while the agent is working? What if an operator needs to approve a rebooking, or something goes wrong and we need to understand what happened? These are the problems that arise when you bring agents into real operational workflows. They aren't edge cases—it's how the world works: distributed, concurrent, and prone to failure.

---

## 3. Five Production Lessons (`2:08`–`3:58`)

**[2:08] Natasha Armbrust:**  
As we deployed more agents into production, we saw these same challenges across very different workflows. And it led to a series of five lessons that each shaped a requirement for how agents need to work.

1. **[2:24] Tasks take time.** Real work is ongoing, and the agent needs to stay with the task as it evolves. That opens up our agents to do more consequential work, like following a situation over days or weeks and responding as changes occur.
2. **[2:42] Trust is often the biggest bottleneck, not intelligence.** If an agent says it rebooked your passengers, you need to know who moved onto which flights and why. Trust comes from being able to verify the agent's work.
3. **[2:58] Failures happen mid-task.** Models and tools will fail along the way. If you've ever built an agent, you know how common this is. A transient network failure can't mean a passenger never gets rebooked.
4. **[3:13] One agent design doesn't fit every workflow.** For our rebooking agent, exploring alternative routes might be open-ended, committing a booking might follow a tightly controlled sequence, and an expensive hotel booking might require an operator's approval. Those need very different patterns of control, and so the workflow shapes the agent.
5. **[3:38] Mistakes repeat without feedback.** How many times have you given your agent the same instructions only to have them mess up the next time? If you're doing this, you and your agent are living in Groundhog Day—the same mistakes over and over. I'd argue the feedback loop matters just as much as the agent loop.

---

## 4. The Agent Stack Architecture & Agent Primitive (`4:01`–`6:57`)

**[4:01] Natasha Armbrust:**  
Taken together, these lessons made us rethink agents as a whole system—from how they run and recover, to how people interact with them, to how developers build them. We had powerful pieces already. AIP Logic let us run AI workflows interactively or—sorry—headlessly. Chatbot Studio gave us interactive experiences, and our work with agents and code showed us how much flexibility developers needed. But operational agents needed all of those capabilities together and more. That meant rethinking the foundation. That's why we built the Agent Stack.

- **[4:40] Ontology:** At the core of the Agent Stack is the Ontology. It gives an agent the same model of work that people use: the objects, relationships, and actions that matter to the workflow.
- **[4:52] Orchestrator:** Next is Orchestrator, our durable infrastructure layer where [agents] can pause and resume without keeping a VM running, and failures don't mean having to start over.
- **[5:04] Agent Engine & Agent Primitive:** On top of that is Agent Engine, which provides our infrastructure for our agents. Agent Engine backs the new agent primitive.
- **[5:13] Agent SDK & Agent Builder:** Then there are multiple ways to build agents: the Agent SDK for code, and Agent Builder for low-code development. Both publish to the same agent primitive.
- **[5:25] Agent Manager:** And Agent Manager is where you find all your agents and observe and monitor them.

**[5:31] Natasha Armbrust:**  
The key insight behind the Agent Stack is that we model the agent itself as a state machine. That lets us represent not just what the agent does next, but how it waits, recovers, and responds to change.

**[5:45] Natasha Armbrust:**  
Before we see this in platform, there are three concepts I want you guys to remember as part of our new agent primitive: **sessions**, **context items**, and **events**.

- **[5:57] Sessions:** Agents run in sessions. For our airline, a session is an ongoing rebooking task. It gives the work continuity through time.
- **[6:06] Context items:** Context items are strongly typed data within the session. They let you control how information is rendered to the model and presented to each participant, like our airline operator.
- **[6:19] Events:** Events bring new information into the session and move the work forward—like another ground delay arriving while the agent is already working.

Together, sessions, context items, and events power the agent primitive: how the work persists, how information is stored and shared, and how the agent responds to change. Remember these, because you'll be seeing them again.

Last time we showed you how to build on this foundation with code with the Agent SDK. Today, Agent Builder brings that same foundation to low-code. Sydney is going to show what that looks like in platform.

---

## 5. Demo: OSDK App, Sessions, and Agent Manager (`7:02`–`10:08`)

**[7:02] Sydney:**  
Cool. Can we switch over to my laptop? Thank you.

Okay, what you're looking at here is an OSDK app built on top of the Ontology and the agent primitive. I'll walk you through the workflow, we'll show how the agent is built in Agent Builder, and end with some thoughts on why agent configuration matters.

So here we're using the example of an airline, Agent Air. Agent Air is based out of New York, and unfortunately there's been a ground stop and flights are being cancelled. We need to rebook passengers, but that's quite a complex task.

- Passengers in the same bookings need to be rebooked together, like the Patel family here.
- You also need to make sure that if passengers have connecting flights, these connecting flights are rescheduled as well, so the passengers end up where they need to go.
- And if there are not enough open seats on flights on the same day and passengers need hotels, reimbursements, meal vouchers, those are appropriately coordinated as well.
- And finally, things are changing really quickly on the ground. We have ad hoc messages like station bulletins that can flag airports or flights to avoid that might not be in other data sources. In this case, Denver is also going through a ground stop, and we probably don't want to reroute passengers through there.

**[8:30] Sydney:**  
It's a lot to consider, but luckily at Agent Air, we have an agent to help us resolve cancellations. So we're kicking it off here, and what you see here on the right is a session. Sessions, as Natasha mentioned, are the first part of the agent primitive. You can see that this session view is really customized for this use case. As a user, I can understand very easily with one glance what this agent is doing, the information that it's reading, what it's referencing, and it gives me confidence in the decisions that this agent is making.

Now, as a developer, we're able to render this custom UI because context items come strongly typed from the backend. We're not just parsing free-text responses from the model. We can actually differentiate between different tool calls, messages, and events. So, let's take a look behind the scenes.

**[9:26] Sydney:**  
This is our same rebooking agent in Agent Manager. Agent Manager is the main entry point for everything about your agent. Natasha will show you more of it later, but for now, let's focus on sessions.

This is the session that we just started. As it runs, you can see what the default view for a session looks like. You can also click into here and see what these raw context items look like under the hood. Now, this default view is pretty good for something that you get out of the box by default. But if you compare it to the custom view that we were able to reimplement in our app, you can see how much more flexibility a custom frontend and structured context items give you as developers.

---

## 6. Demo: Configuring Reliable Agents in Agent Builder (`10:10`–`15:32`)

**[10:10] Sydney:**  
Now let's go one level deeper and take a look at how this agent is defined in Agent Builder.

So, a lot of these configurations in Agent Builder will feel familiar if you've built with the platform. I have a really basic agent setup here. It was really quick to build—it took me less than 10 minutes—and it works pretty well in a demo, as you saw. But flight rebooking is quite complex, especially at larger airports when there are hundreds of bookings to go through. And the agent can sometimes make silly mistakes, like forgetting to read all the documents or telling you it's done before it actually is. And we've all seen this working with LLMs. It's fine for a demo, but not really good enough for production. And so let's talk through a few of these common problems and how we solve them in Agent Builder.

### 6.1 Deterministic Pre-Run Logic (`11:05`–`12:22`)
**[11:05] Sydney:**  
So, the first thing you would notice in my system prompt is that I'm trying really hard to get this agent to call this action before it does anything else. You've probably seen similar wording in other system prompts like "MAKE NO MISTAKES" in all caps, or asking your agent to be careful and think harder. And that works sometimes, but it's very inefficient—you're wasting tokens just asking the model to do something that you know should happen.

With Agent Builder, I have a lot more control over the agent loop. And so we have a section on the left that lets me configure logic to run before the agent runs. And I can simply find the action, add it, and this also lets me set values deterministically that the agent was originally setting before. And I'm going to rename this nicely: `Create plan`.

And so we're no longer relying on the model to provide the right inputs for actions that we know need to happen. I can now remove the action from the tools that are available to the agent and also remove my very aggressive system prompt. Much better. Now you have more control over the agent loop with fewer tokens.

### 6.2 Deterministic Custom Reading Tools (`12:24`–`14:01`)
**[12:24] Sydney:**  
Now another inefficiency you'll see if I just quickly run this preview here is that the agent will actually start by doing a lot of deterministic reading in SQL. And it's quite deterministic because the agent always needs to load policies and forecasts. And instead of having the agent figure out Ontology SQL, knowing what filters to apply, I can simply give the agent a deterministic reading tool. And this is really easy with custom tools.

So I'm going to name this `get_current_policies`. This tool does not require any inputs, but I do need to look for policies. And I don't want the agent to just read all of the policies—I actually want to be able to filter on just the policies that are currently relevant. And so it needs to be effective from before the current date. This is a filter that the agent would have to know how to apply as well, or it'll risk loading way more data. And then I can print this as a—sorry, wrong button—CSV to the agent.

And now a custom tool is important because the shape of tools defines how the agent works. And by doing this, we're guaranteeing that the agent will always read the right set of policies with the right filters every time. Another category of avoidable errors that we've eliminated.

### 6.3 Code Execution Sandbox (`14:05`–`15:32`)
**[14:05] Sydney:**  
Our final problem with this agent is that we're asking the agent to do a bit of mental math. The part of rebooking that's actually agentic is coming up with the rebooking strategy—knowing which flights to prioritize and which airports to avoid. But the work to actually match bookings to flights once you have this strategy is actually deterministic. And so if we can let the agent write an algorithm dynamically based on the current constraints, it would actually not even need to load all of the bookings into context, and it would let this agent solve this problem much faster and at a much higher scale.

This is exactly what the code execution tool enables. Your agent can write code and execute it in a secure sandbox. It retains the flexibility of being able to respond to all these different types of requirements while keeping the quality and correctness of the solution really high.

The sandbox also exposes common libraries for analysis, computation, and artifact generation, plus platform APIs for loading data directly from the Ontology. Code execution is widely used in coding agents because it lets models work with data far more efficiently and at a much higher scale. And we're really excited to bring it to operational workflows.

---

## 7. Quality, Speed, and Cost Impact Across Model Tiers (`15:35`–`18:55`)

**[15:35] Sydney:**  
Now, if we switch back to slides, in the last couple of minutes, we've taken an agent that works but is inconsistent to one where we have much more control over the agent loop because you can configure logic to run before and after the model. We've eliminated a lot of flakiness with custom tools, and the agent is able to run at a much higher scale more reliably with code execution. Let's see what this actually looks like in a chart.

On this graph, on the y-axis, we have **quality**: how good is the agent's proposed rebooking solution for Agent Air? Did it cover all the bookings? Did it minimize cost? And did it maximize customer satisfaction? And on the x-axis, we have **speed**: how fast was the agent at coming up with a solution?

Now, this is the agent configuration that we started with—just basic read and write tools. And if we take three different models at three different weights and use them to power the exact same agent configuration, they line up:
- A heavyweight model like **Astra** is faster at coming up with a solution because it required fewer turns.
- A lightweight model like **Luna**, even though it's faster per turn, took way more turns to solve the same problem. So it's slower and ultimately also produced a lower-quality solution.

**[16:55] Sydney:**  
But now what if we gave the agent more efficient tools, like the ones we just talked about—custom tools, running actions and variables, enabling bulk reads and writes? You can see speed and quality improve for all agents. This makes sense.

**[17:11] Sydney:**  
Now what if we gave the agent an even more advanced tool like **code execution**? Something interesting happens here. The agents backed by **Sol** and **Astra** both improved again, as you would expect, since the model is able to offload deterministic calculation to code. But interestingly, the agent backed by the mediumweight model [Sol] actually did slightly better and ran slightly faster than the agent backed by Astra, a heavyweight model. The code execution sandbox normalized the amount of reasoning it takes to solve this particular problem. And so you can see a mediumweight model, which runs faster, outperform a heavyweight model.

Now I'm not going to claim that code execution is going to magically make all of your use cases better. But in a lot of cases where there is a split between deterministic and non-deterministic components like rebooking, the takeaway here is that tool adjustments can make these workflows run faster at higher quality on cheaper or more specialized models.

**[18:12] Sydney:**  
And this is even more prominent if you consider the cost differences between these models. The size of the bubble here represents the cost of a single session. An Astra session is about 10 times more expensive than Sol. So just by configuring better tools, you'll get a faster and cheaper agent, which really matters at scale when you're running a ton of these sessions a day.

So to recap, you've seen how you can configure an agent in Agent Builder, debug sessions in Agent Manager, build custom UI on top of agent sessions and OSDK, and understand how Agent Builder tools can help you run your agents faster, cheaper, and more reliably. With that, I'll hand you back to Natasha, who will show you more of Agent Manager and what you can do with your published agents.

---

## 8. Demo: Pro-Code Agent SDK, Live Events, Agent Manager & Third-Party Adapters (`19:00`–`23:36`)

**[19:00] Natasha Armbrust:**  
Sydney showed us how to build an agent. I want to walk through the affordances you get once you have one. We'll pop back over to the demo.

So you get the same views and out-of-the-box debugging tools regardless of how you build. Sydney showed a low-code agent, so I wanted to show a pro-code version. This agent is defined using the Agent SDK and similarly rebooks passengers based off of cancellations and delays.

The agent configuration is done through this `defineAgent` block provided by the Agent SDK. And here we have our context items and our events, like we mentioned before. And remember, one agent design doesn't fit every workflow. The SDK gives developers the flexibility to define the behavior their workflow needs.

And for our rebooking workflow, flights often get delayed—and sometimes delayed again and again. Some of you might have experienced that coming to Miami. Our agent can't make a rebooking plan and assume that the world will stay still. So to signal the agent as updates come in, I've defined a custom `liveUpdate` event in Automate.

When a live update comes in, I can either create a new session with my agent or send an event to an existing session. So this automation is configured to send the live update event to our existing session when a new delay or cancellation arrives.

**[20:39] Natasha Armbrust:**  
We can see this all come together in Agent Manager. I'll go to a previous session that I ran in the debug view. And on the timeline, we can see the internal events that move the agent forward, as well as our external event. This live update here comes in multiple times as the agent is operating. And if I wanted to simulate what the session looked like before and after this update, I can view historical snapshots and go back in time.

You get all of this out-of-the-box UI for free once you have an agent, and you're empowered to build your own views on top of the agent primitive using the Agent Engine APIs.

**[21:25] Natasha Armbrust:**  
So now we see a session and we've seen one of the events come in. I'm going to simulate sending an event directly to the agent in Agent Manager. So I'll just take the payload here of this previous live update.

**[21:48] Natasha Armbrust:**  
So with the Agent SDK, I can control exactly how the event is presented to the agent as it's doing work. In this case, we load our event and render it to the agent. It gets rendered into the session as a custom context item, and this event will wake our agent back up.

So we can see it here on the timeline. In this case, the agent already processed this update—it was the same live update that the agent got before—and we can see it recognizes and explains that the rebooking plan doesn't need to change.

So remember our second lesson: that trust is often the biggest bottleneck. Here we can inspect what information the agent received and how it responded. We can test behavior and inspect the results all in the same place because it's backed by the agent primitive, and these UIs exist for pro-code and low-code.

**[22:42] Natasha Armbrust:**  
We've shown the Automate integration, and you also get integrations for Workshop and OSDK alongside debugging and observability views in Agent Manager and more. And we know that many of you have built agents with existing SDKs, and we want to make it easy to bring them into the agent primitive and get the same benefits.

So we're publishing out-of-the-box adapters for common SDKs. This is an agent built using the OpenAI SDK that similarly rebooks passengers after delays. And it has custom context items and events, it runs in sessions, and shows up in Agent Manager—just like the agents built with our Agent SDK or Agent Builder. We know one agent design doesn't fit every workflow, so you have the flexibility in how you build while getting a shared view of your agent and integration points across the platform.

---

## 9. Closing: Revisiting the Five Production Lessons (`23:40`–`25:16`)

**[23:40] Natasha Armbrust:**  
Let's come back to the question we started with, which is: what does it take to make an agent work in production?

If we return to our five lessons, we can see how what we've shown addresses each one:
1. **Tasks take time:** Our rebooking agent runs in sessions that last forever, which means it can keep working over time and respond when a new flight is cancelled.
2. **Trust is the bottleneck:** Sessions composed of strongly typed context items let us build rich UIs for operational users to understand what the agent did and build trust in the work.
3. **Failures happen mid-task:** Orchestrator provides durable infrastructure that lets our agent recover from failures, so a failed call doesn't mean an abandoned task.
4. **One design doesn't fit every workflow:** The Agent SDK gives us the flexibility to build different kinds of agents, and Agent Builder makes those capabilities accessible through low-code, so the workflow can shape the agent.
5. **Mistakes repeat without feedback:** The record of what happened—the timeline we saw in Agent Manager—gives us the evidence to understand failures, create feedback loops, and improve the agent so it doesn't repeat the same mistakes. Our next talk will show how we actually do that.

**[24:50] Natasha Armbrust:**  
Everything that we built has made me optimistic about the future as we roll out the Agent Stack with our customers. We're already seeing what becomes possible: an agent advocating for a patient throughout their hospital stay, reducing costs for the airline and improving the passenger experience. That opportunity comes with responsibility. It also gives us a chance to move beyond today's trade-offs. That's what excites me about the Agent Stack and what we're looking forward to building with you.
