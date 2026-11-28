# Agent Stack | DevCon 7

- **Event**: `devcon7` (#2)
- **URL**: https://www.youtube.com/watch?v=ZZEv9ZwtVXw
- **Duration**: `25:20` (`1520`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=7`, `input_tokens=144278`, `output_tokens=7307`)

---

- [00:00] This is our presentation on the Agent Stack. I'm Natasha Armbrust, a group lead here at Palantir.
- [00:06] And I'm Sinnie, also a group lead at Palantir.
- [00:10] At last DevCon, we introduced the Agent Stack, and our pro-code agent SDK, built from what we learned deploying agents into production alongside our customers. Many of you in this very room. We dove into Orchestrator, Agent Engine, and the Agent SDK. And at the end, I teased two new products, Agent Manager and Agent Builder. Well, today, they're here, and I'm excited to launch both. We'll walk through how the Agent Stack models agents, build an agent with Agent Builder, and see all the capabilities you get once you have an agent. But first, I want to go back to basics. The Agent Stack was built around a simple question: What does it take to make an agent work in production? To figure this out, let's look at a simple version of an agent. This agent rebooks passengers onto new flights after cancellations and ground delays. We'll use this workflow throughout the presentation. It's a good proxy for any workflow with changing conditions, multiple participants, and systems that need to coordinate. This agent is built using an open source SDK. It's basically a model with tools and a while loop. And this might be what you'd start off with if you're trying to build an agent. But what if the tool call fails? What if another ground delay comes in while the agent is working? What if an operator needs to approve a rebooking? Or something goes wrong, and we need to understand what happened? These are the problems that arise when you bring agents into real operational workflows. They aren't edge cases. It's how the world works: distributed, concurrent, and prone to failure. As we deployed more agents into production, we saw these same challenges across very different workflows. And it led to a series of five lessons that each shaped a requirement for how agents need to work. First, tasks take time. Real work is ongoing, and the agent needs to stay with the task as it evolves. That opens up our agents to do more consequential work, like following a situation over days or weeks, and responding as changes occur. Second, trust is often the biggest bottleneck, not intelligence. If an agent says it rebooked your passengers, you need to know who moved on to which flights and why. Trust comes from being able to verify the agent's work. Third, failures happen mid-task. Models and tools will fail along the way. If you've ever built an agent, you know how common this is. A transient network failure can't mean a passenger never gets rebooked. Fourth, one agent design doesn't fit every workflow. For our rebooking agent, exploring alternative routes might be open-ended, committing a booking might follow a tightly controlled sequence, and an expensive hotel booking might require an operator's approval. Those need very different patterns of control, and so the workflow shapes the agent. And finally, mistakes repeat without feedback. How many times have you given your agent the same instructions only to have them mess up the next time? If you're doing this, you and your agent are living in Groundhog Day, the same mistakes over and over. I'd argue the feedback loop matters just as much as the agent loop.
[03:50] **Speaker 1:** are living in Groundhog Day: the same mistakes over and over.

[03:55] I'd argue the feedback loop matters just as much as the agent loop.

[04:01] Taken together, these lessons made us rethink agents as a whole system,

[04:06] from how they run and recover, to how people interact with them, to how developers build them.

[04:13] We had powerful pieces already.

[04:16] AIP Logic let us run AI work to fi- workflows interactively,

[04:19] or, sorry, headlessly.

[04:21] Chatbot Studio gave us interactive experiences.

[04:24] And our work with agents in code showed how showed us how much flexibility developers needed.

[04:30] But operational agents needed all of those capabilities together and more.

[04:35] That meant rethinking the foundation.

[04:37] That's why we built the Agent Stack.

[04:41] At the core of the Agent Stack is the ontology.

[04:44] Gives an agent the same model of work that people use:

[04:47] the objects, relationships, and actions that matter to the workflow.

[04:52] Next is Orchestrator, our durable infrastructure layer,

[04:56] where can pause and resume without keeping a VM running,

[05:00] and failures don't mean having to start over.

[05:05] On top of that is Agent Engine,

[05:07] which provides our infrastructure for our agents.

[05:09] Agent Engine backs the new agent primitive.

[05:14] Then there are multiple ways to build agents:

[05:16] the Agent SDK for code

[05:18] and Agent Builder for low-code development.

[05:22] Both publish to the same agent primitive.

[05:26] And Agent Manager is where you find all your agents and observe and monitor them.

[05:32] The key insight behind the Agent Stack is that we model the agent itself as a state machine.

[05:38] That lets us represent not just what the agent does next,

[05:41] but how it waits, recovers, and responds to change.

[05:46] Before we see this in platform,

[05:48] there are three concepts I want to remember, I want you guys to remember, as part of our new agent primitive:

[05:53] sessions, context items, events.

[05:58] Agents run in sessions.

[06:00] For our airline, a session is an ongoing rebooking task.

[06:04] It gives the work continuity through time.

[06:08] Context items are strongly typed data within the session.

[06:12] They let you control how information is rendered to the model

[06:15] and presented to each participant, like our airline operator.

[06:19] Events bring new information into the session

[06:23] and move the work forward, like another ground delay arriving while the agent is already working.

[06:29] Together, sessions, context items, and events power the agent primitive:

[06:34] how the work persists, how information is stored and shared, and how the agent responds to change.

[06:41] Remember these because you'll be seeing them again.

[06:46] Last time, we showed you how to build on this foundation with code with the Agent SDK.

[06:51] Today, Agent Builder brings that same foundation to low code.

[06:55] Syni is going to show what that looks like in platform.

[07:02] **Speaker 2:** Cool. Can we switch over to my laptop?

[07:08] Thank you. Okay.

[07:09] What you're looking at here is an OSDK app built on top of the ontology and the agent primitive.

[07:16] I'll walk you through the workflow. We'll show how the agent is built in Agent Builder,

[07:20] and end with some thoughts on why agent configuration matters.

[07:25] So here, we're using the example of an airline, Agent Air.

[07:29] Agent Air is based out of Newark, and, unfortunately, there's been a ground stop and flights are being canceled.

[07:34] We need to rebook passengers, but that's quite a complex task.

[07:41] So passengers in the same bookings need to be rebooked together,

[07:44] like the Patel family here.

[07:47] You also need to make sure that if passengers have connecting flights,
[07:56] And if there are not enough open seats on flights on the same day and passengers need hotels, reimbursements, meal vouchers, those are appropriately, uh, coordinated as well.  
[08:10] And finally, things are changing really quickly on the ground.  
[08:15] We have ad hoc messages like station bulletins that can flag airports or flights to avoid that might not be in other data sources.  
[08:23] In this case, Denver is also going through a ground stop and we probably don't want to reroute passengers through there.  
[08:30] It's a lot to consider.  
[08:32] But luckily, at Agent Air, we have an agent to help us resolve cancellations.  
[08:37] So, we're kicking it off here.  
[08:40] And what you see here on the right is a session.  
[08:42] Sessions, as Natasha mentioned, are the first part of the Agent primitive.  
[08:47] You can see that this session view is really customized for this use case.  
[08:52] As an user, I can understand very easily with one glance what this agent is doing, the information that it's reading, what it's referencing, and it gives me confidence in the decisions that this agent is making.  
[09:05] Now, as a developer, we're able to render this custom UI because context items come strongly typed from the backend.  
[09:14] We're not just parsing free text responses from the model, we can actually differentiate between different tool calls, messages, and events.  
[09:21] So, let's take a look behind the scenes.  
[09:26] This is our same rebooking agent in Agent Manager.  
[09:30] Agent Manager is the main entry point for everything about your agent.  
[09:33] Natasha will show you more of it later, but for now let's focus on sessions.  
[09:38] This is the session that we just started.  
[09:41] As it runs, you can see what the default view for a session looks like.  
[09:45] You can also click into here and see what these raw context items look like under the hood.  
[09:52] Now, this default view is pretty good for something that you get out of the box by default, but if you compare it to the custom view that we were able to reimplement in our app, you can see how much more flexibility a custom frontend and structured context items give you as developers.  
[10:10] Now, let's go one level deeper and take a look at how this agent is defined in Agent Builder.  
[10:21] So, a lot of these configurations in Agent Builder will feel familiar if you've built with the platform.  
[10:28] I have a really basic agent setup here. It was really quick to build, it took me less than 10 minutes, and it works pretty well in a demo, as you saw.  
[10:36] But flight rebooking is quite complex, especially at larger airports when there are hundreds of bookings to go through.  
[10:42] And the agent can sometimes make silly mistakes like forgetting to read all the documents or tell you it's done before it actually is, and we've all seen this working with LLMs.  
[10:54] It's fine for a demo, but not really good enough for production.  
[10:59] And so let's talk through a few of these common problems and how we solve them in Agent Builder.  
[11:06] So, the first thing you would notice in my system prompt is that I'm trying really hard to get this agent to call this action before it does anything else.  
[11:15] You've probably seen similar wording in other system prompts like "MAKE NO MISTAKES" in all caps or ask your agent to like, "Be careful and think harder."  
[11:24] And that works sometimes, but it's very inefficient, like you're wasting tokens just asking the model to do something that you know should happen.  
[11:34] With Agent Builder, I've a lot more control over the agent loop.  
[11:39] And so we
[11:44] configure uh logic to run before the agent runs, and I can simply find the action,  
[11:49] add it,  
[11:51] and this also lets me set values deterministically that the agent was originally setting before. Now I'm going to rename this nicely:  
[11:59] Create  
[12:02] Plan.  
[12:04] And so, we're no longer relying on the model to provide the right inputs for actions that we know need to happen.  
[12:10] I can now remove the action from the tools that are available to the agent  
[12:14] and also remove my very aggressive system prompt.  
[12:18] Much better.  
[12:20] Now you have more control over the agent loop  
[12:23] with fewer tokens.  
[12:25] Now, another inefficiency you'll see if I just quickly run this preview here  
[12:29] is that the agent will actually start by doing a lot of deterministic reading in SQL.  
[12:35] And it's quite deterministic because the agent always needs to load policies  
[12:40] and forecasts,  
[12:41] and instead of having the agent, you know, figure out ontology SQL, knowing what filters to apply,  
[12:48] I can simply give the agent a deterministic reading tool.  
[12:52] And this is really easy with custom tools.  
[12:55] And so I'm going to name this  
[12:57] uh get  
[12:59] Current  
[13:00] Policies.  
[13:00] Um this tool does not require any inputs,  
[13:04] but I do need to—  
[13:09] I can look for Policies.  
[13:12] And I don't want the agent to just read all of the policies, I actually want to be able to filter  
[13:18] on just the policies that are currently relevant.  
[13:22] And so it needs to be effective  
[13:24] from before  
[13:26] the current date, and this is a filter that the agent would have to know how to apply as well or it will risk loading way more more data.  
[13:33] And then I can print this  
[13:35] as a—  
[13:36] sorry, wrong button—  
[13:37] CSV  
[13:39] to the agent.  
[13:43] And now,  
[13:46] a custom tool is important because the shape of tools defines how the agent works.  
[13:51] And by doing this, we're guaranteeing that the agent would always read the right set of policies  
[13:57] with the right filters every time. Another category of avoidable errors that we've eliminated.  
[14:05] Our final problem with this agent  
[14:08] is that we're asking the agent to do a bit of mental math. The part of rebooking that's actually agentic is coming up with the rebooking strategy,  
[14:17] knowing which flights to prioritize and which airports to avoid, but the work to actually match bookings  
[14:24] to flights once you have this strategy  
[14:27] is actually deterministic.  
[14:29] And so if we can let the agent write an algorithm dynamically  
[14:34] based on the current constraints, it would actually not even need to lo- load all of the bookings into context, and it would let this agent solve this problem much faster and at a much higher scale.  
[14:47] This is exactly what the code execution tool enables.  
[14:53] Your agent can write code and execute it in a secure sandbox.  
[14:59] It retains the flexibility of being able to respond to all these different types of requirements, while keeping the quality and correctness of the solution really high.  
[15:10] The sandbox also exposes common libraries for analysis, computation, and artifact generation,  
[15:17] plus platform APIs for loading dir- data directly from the ontology.  
[15:22] Code execution is widely used  
[15:24] in coding agents because it lets models work with data far more efficiently and
[15:25] in coding agents because it lets models work with data far more efficiently

[15:29] and at a much higher scale. And we're really excited to bring it to operational workflows.

[15:35] Now, if we switch back to slides,

[15:38] in the last couple of minutes, we've taken an agent that works, but is inconsistent,

[15:43] to one where we have much more control over the agent loop because you can configure

[15:48] logic to run before and after the model.

[15:52] We've eliminated a lot of flakiness with custom tools.

[15:55] And the agent is able to run at a much higher scale, more reliably, with code execution.

[16:01] Let's see what this actually looks like in a chart.

[16:04] On this graph, on the y-axis, we have quality.

[16:07] How good is the agent's proposed rebooking solution for Asian Air?

[16:11] Did it cover all the bookings? Did it maximize cost—minimize cost and did it maximize customer satisfaction?

[16:17] And then on the x-axis, we have speed. How fast was the agent at coming up with a solution?

[16:23] Now, this is the agent configuration that we started with,

[16:26] just basic read and write tools.

[16:29] And if we take three different models at three different weights and use them to power the exact same agent configuration,

[16:35] they line up.

[16:37] A heavyweight model like Astra is faster at coming up with a solution because it required fewer turns.

[16:44] And a lighter weight model like Luna, even though it's faster at turning, took way more turns to solve the same problem. So it's slower,

[16:51] and ultimately, also produced a lower quality solution.

[16:56] But now what if we gave the agent more efficient tools

[16:59] like the ones we just talked about: custom tools, running actions and variables, enabling bulk reads and writes?

[17:04] You can see speed and quality improve for all agents.

[17:08] This makes sense.

[17:10] Now, what if we gave the agent an even more advanced tool like code execution?

[17:15] Something interesting happens here.

[17:18] The agents backed by Sol and Astra, both improved again as you would expect since the model is able to offload deterministic calculation to code.

[17:27] But interestingly, the agent backed by the medium-weight model actually did slightly better and ran slightly faster than the agent backed by Astra, a heavyweight model.

[17:37] The code execution sandbox normalized the amount of reasoning it takes to solve this particular problem,

[17:44] and so you can see a medium-weight model, which runs faster, outperform a heavyweight model.

[17:51] Now, I'm not going to claim that code execution is going to magically make all of your use cases better,

[17:56] but in a lot of cases where there is a split between deterministic and non-deterministic components,

[18:01] like rebooking,

[18:03] the takeaway here is that tool adjustments can make these workflows run faster,

[18:07] at higher quality,

[18:09] on cheaper or more specialized models.

[18:12] And this is even more prominent if you consider the cost differences between these models.

[18:17] The size of the bubble here represents the cost of a single session.

[18:21] An Astra session is about 10 times more expensive than Sol.

[18:24] So just by configuring better tools, you'll get a faster and cheaper agent,

[18:29] which really matters at scale when you're running a ton of these sessions a day.

[18:34] So to recap,

[18:36] you've seen how you can configure an agent in Agent Builder,

[18:39] debug sessions in Agent Manager,

[18:42] build custom UI on top of agent sessions in OSDK,

[18:46] and understand how Agent Builder tools can help you run your agents faster,

[18:50] cheaper, and more reliably.

[18:52] With that, I'll hand you back to Natasha, who will show you more of Agent Manager and what you can do with your published agents.

[19:00] **Presenter 2 (Natasha):** Xin Yi showed

[19:01] us how to build an agent. I want to walk through the affordances you get once you have one.

[19:08] We'll pop back over to the demo.

[19:10] So, you get the same views and out-of-the-box uh debugging tools regardless of how you build.

[19:16] So, Xin Yi showed a low-code agent, so I wanted to show um a
[19:21] The, um this agent is defined using the Agent SDK,
[19:26] and, similarly, rebooks passengers based off of cancellations and delays.
[19:32] The agent configuration is done through this `defineAgent` block provided by the Agent SDK.
[19:39] And here, we have our context items
[19:42] and our events, like we mentioned before.
[19:46] And remember, one agent design doesn't fit every workflow. The SDK
[19:50] gives developers the flexibility to define the behavior their workflow needs.
[19:56] And for our rebooking workflow,
[19:57] flights often get delayed.
[20:00] And sometimes delayed again.
[20:02] And again.
[20:03] Some of you might have experienced that coming to Miami.
[20:07] Our agent can't make a rebooking plan and assume that the world will stay still.
[20:11] So, to signal the agent as updates come in,
[20:15] I've defined a custom live update event.
[20:20] In Automate,
[20:22] when a live update comes in, I can either create a new session with my agent, or send an event to an existing session.
[20:30] So this automation is configured to send the live update event to our existing session
[20:35] when a new delay or cancellation arrives.
[20:39] We can see this all come together
[20:41] in Agent Manager.
[20:43] I'll go to a previous session that I ran
[20:47] in the debug view.
[20:48] And on the timeline, we can see the internal events that move the agent forward,
[20:53] as well as our external event. This live update here comes in
[20:57] multiple times as the agent is operating.
[21:01] And if I wanted to simulate what the session looked like before
[21:05] and after this update,
[21:07] I can view historical snapshots and go back in time.
[21:12] You get all of this out-of-the-box UI for free once you have an agent.
[21:17] And you're empowered to build your own views on top of the agent primitive
[21:20] using the Agent Engine APIs.
[21:25] So now we see a session and we've seen one of the events come in.
[21:28] I'm going to simulate sending an event directly to the agent in Agent Manager.
[21:35] So I'll just take the payload here of this previous live update.
[21:49] So with the Agent SDK, I can control I can control
[21:51] exactly how the event is presented to the agent as it's doing work.
[21:55] In this case, we load our event and render it to the agent. Gets rendered into the session
[22:01] as a custom context item. And this event will wake our agent back up.
[22:07] So we can see it here on the timeline.
[22:10] And in this case, the agent already processed this update. It was the same site
[22:14] same live update that the agent got before. And we can um see it recognizes and explains that the rebooking plan doesn't need to change.
[22:22] So remember our second lesson, that trust is often the biggest bottleneck.
[22:27] Here we can inspect what information the agent received and how it responded.
[22:31] We can test behavior and inspect the results all in the same place because it's backed by the agent primitive.
[22:37] And these UIs exist for pro and low-code.
[22:42] And we know um so we've shown the Automate integration,
[22:45] and you also get integrations for Workshop, OSDK, alongside debugging and observability views in Agent Manager and more.
[22:52] And we know that many of you have built agents with existing SDKs, and we want to make it easy to bring them into the agent primitive
[22:59] and get the same benefits.
[23:02] So we're publishing out-of-the-box adapters for common SDKs.
[23:07] This is a
[23:09] agent
- **[23:16] Speaker:** And it has custom context items and events.
- **[23:20] Speaker:** It runs in sessions and shows up in Agent Manager, just like the agents built with our Agent SDK or Agent Builder.
- **[23:28] Speaker:** We know one agent design doesn't fit every workflow, so you have the flexibility in how you build while getting a shared view of your agent and integration points across the platform.
- **[23:41] Speaker:** Let's come back to the question we started with, which is what does it take to make an agent work in production?
- **[23:48] Speaker:** If we return to our five lessons, we can see how what we've shown addresses each one.
- **[23:54] Speaker:** Our rebooking agent runs in sessions that last forever, which means it can keep working over time and respond when a new flight is canceled.
- **[24:02] Speaker:** Sessions composed of strongly typed contexts context items let us build rich UIs for operational users to understand what the agent did and build trust in the work.
- **[24:13] Speaker:** Orchestrator provides durable infrastructure that lets our agent recover from failures, so a failed call doesn't mean an abandoned task.
- **[24:21] Speaker:** The Agent SDK gives us the flexibility to build different kinds of agents, and Agent Builder makes those capabilities accessible through low code, so the workflow can shape the agent.
- **[24:33] Speaker:** The record of what happened, the timeline we saw on Agent Manager, gives us the gives us the evidence to understand failures, create feedback loops, and improve the agent so it doesn't repeat the same mistakes. Our next talk will show how we actually do that.
- **[24:50] Speaker:** Everything that we built has made me optimistic about the future. As we roll out the agent stack with our customers, we're already seeing what becomes possible: an agent advocating for a patient throughout their hospital stay, reducing costs for the airline, and improving the passenger experience.
- **[25:07] Speaker:** That opportunity comes with responsibility. It also gives us a chance to move beyond today's tradeoffs.
- **[25:14] Speaker:** That's what excites me about the Agent Stack and what we're looking forward to building with you.
