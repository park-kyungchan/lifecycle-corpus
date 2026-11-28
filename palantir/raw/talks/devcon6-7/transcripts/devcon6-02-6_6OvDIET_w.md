# Ankit Shankar Opening Remarks | DevCon 6

- **Event**: `devcon6` (#2)
- **URL**: https://www.youtube.com/watch?v=6_6OvDIET_w
- **Duration**: `9:30` (`570`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=3`, `input_tokens=53938`, `output_tokens=2590`)

---

Here is the verbatim transcript of the spoken words from the specified video segment:

[00:00] Good morning.  
[00:01] I'm really excited about what we have to show today, and I'd like to frame some of what you are going to see next.  
[00:09] Palantir has shipped real agents to production to help our customers achieve their mission.  
[00:16] For example, agents that help discharge patients faster,  
[00:20] leading to more patients treated.  
[00:22] Or agents that process mortgage applications to get loans approved faster.  
[00:27] Or first-party agents that help you build faster, like AIP Assist,  
[00:31] or leverage your ontology, like AIP Analyst.  
[00:35] Through forward-deployed engineering, we found what's necessary to actually earn those wins.  
[00:41] Today, we're launching those as new capabilities.  
[00:46] To motivate this, let's try and build an agent to see some of the challenges that, uh, come up as you go through this process.  
[00:55] This is the "before" in the before-and-after process.  
[00:59] Uh, so we're going to see some things that that might make this challenging.  
[01:03] We can start with a trivial agent for something that searches for data and answers questions, just to demonstrate this.  
[01:11] So, first we need a model.  
[01:13] It takes inputs, mostly text, but also things like images,  
[01:18] audio, and video, uh, and descriptions of tools,  
[01:22] so that it can use those to interact with other systems.  
[01:25] It then produces outputs, like text,  
[01:29] images, uh, thinking and reasoning traces, and tool calls.  
[01:35] This is DevCon, so let's see this in code.  
[01:37] Uh, it typically looks something like this.  
[01:40] And this is using one of the open source AI libraries, but you can swap out any of those, the same concepts apply.  
[01:47] We provide some input to the model as messages.  
[01:50] We can add a tool, in this case, let's say, a simple dataset search tool.  
[01:55] It has an input schema and a function to actually execute.  
[02:00] This function typically will do some things like loading some data  
[02:05] and then formatting the results.  
[02:08] This should look familiar if you've built any sort of agents, both in the platform or just elsewhere.  
[02:15] In practice, though, you end up with a lot more complexity.  
[02:20] Here's a tool in AIP Assist that has a very rich set of presentation states  
[02:26] and interactivity.  
[02:28] The model can trigger a build, or a user can trigger a build.  
[02:32] The build service can update the state of this build.  
[02:36] A user can say, "I actually don't want to block this agent on waiting for this build, and I want to just proceed anyway."  
[02:42] There's a lot of different ways you can actually engage with, uh, the process that the agent is going through.  
[02:48] It's more of a state machine than a simple function.  
[02:53] And this is one example, but, in practice, many agents are multiplayer like this.  
[02:58] Along with the model, you have participants like the user expressing their intent, or external systems updating the state of the world.  
[03:05] And expressing this can be challenging, but ignoring this makes it much harder for users to engage with and steer the agent.  
[03:14] Let's say we get past those challenges,  
[03:17] and we want to go in and add a front end.  
[03:20] Why do we even need a front end? And what makes a good front end?  
[03:23] Well, if we want to build agents that are doing real work, this means that we need to be able to understand their work and build trust before increasing their autonomy.  
[03:32] This means putting agents in front of the decision-makers: the nurse, the foreman, the network engineer.  
[03:39] We want to present context in the natural UI for it, at the right resolution for those decision-makers.  
[03:46] We want the proof that the agent did the right work, and to see the state of the world as it went in and made those decisions.  
[03:54] Let's zoom in to our example.  
[03:57] In code,  
[03:59] the models and
[04:10] We've already star-, we're already starting to see some of the trickiness here. Things like tool parameters being untyped, and outputs being more oriented around what we're showing the model than what we want to represent to be able to go out and build the interfaces that we care about. We're losing a lot of that structure that we need to be able to on-, interpret a session that an agent goes through.  
[04:36] Working with what we have, we can render a session that looks something like this. Uh and the main part to pay attention to here is the detail of how we actually show something like tool calls.  
[04:50] It might look something like this.  
[04:52] But we actually want to render this UI in some sort of structured way. Maybe we want to show a table with formatted results, or we want to show something else that represents it in the way that our decision-makers think about uh think about it.  
[05:05] This often means we have to do things like reload the data. But the data the world might have changed and we might be showing a state that is not what the agent saw when it was going and making these these decisions.  
[05:16] And the alternative of parsing out what we see from what we're showing the model is equally messy and and unreliable.  
[05:27] The- these challenges go beyond just building interfaces. Even though building interfaces is a critical part of actually putting your agents in production and building that trust, we also need it because we want to be able to compound over time.  
[05:40] We want to use this structure to aggregate and understand what is and isn't working in the different sessions that we have. What are the patterns of success and failure?  
[05:50] And how can we improve our agent over time?  
[05:54] This is where that compounding is is key, and this is a ingredient we need to get that.  
[06:00] In addition to all of these problems, we also have the challenge of durable execution.  
[06:06] Agents go through all of these complex series of interactions across several states.  
[06:12] Failures from model APIs, which are not uncommon, uh or external systems can leave an agent process in an incomplete state.  
[06:21] Production agents need to be resilient to this type of failure. And this is doubly true with agents that can span not just minutes, but hours, days, or weeks.  
[06:33] And when you're working against critical workflows like being able to address patient care, you can't drop these sessions on the ground. You have to be able to address them uh and make sure they work reliably.  
[06:48] And those are only some of the challenges that we see.  
[06:50] We also have things like security. How can we make sure that the scope of an agent is the minimum needed to complete a task to defend against the risks that you have? Or the handling of retry semantics, or concurrency, or observability and optimization of the end-to-end workflow instead of an individual session.  
[07:09] Or things like model migration when token costs run rampant. Or when a new model comes out, deciding if it's the right tool for the task.  
[07:18] Bringing agents to production takes a lot.  
[07:23] Today, we're launching the Agent Stack:  
[07:26] a set of products to help you build production agents with the lessons that we've learned built uh built-in.  
[07:33] This is an overview of what- of what you'll see across some of the next launches.  
[07:38] First, we need a durable execution layer.  
[07:42] Orchestrator provides this foundation with isolation, security, and observability out of the box, and it's built to efficiently manage these executions

<!-- segment 07:40-09:35 (untrimmed overlap) -->
[07:40] [Speaker]: execution layer. Orchestrator provides this foundation with isolation, security, and observability out of the box, and it's built to efficiently manage these executions across long time scales. Once we have the infrastructure, we need an agent primitive that can represent the different shapes of agents that you want to build. And there's a lot of different ways you can construct these agents. Agent Engine provides this with an expressive API that makes common workflows easy, but allows you to express more complicated agents in production. We want both our pro code developers and low code builders to use this primitive in a first-class way. For pro code, Agent SDK exposes a strongly-typed API with a high-level API for common operations, and a low-level API for that fine-grain control. And for low-code builders, Agent Builder gives you the uninterpretable interface to the same building blocks. Once you build your agents, understanding how they are used in the field is critical to making sure they are working as intended and improving them. Agent Manager gives you the telemetry and observability to do this for all the agents you deploy on the platform. And just as important as v1, is vn+1. When you want to reduce cost or optimize for the right model for the task, AIP Evolve can automatically do that for you across your entire workflow, end to end. And of course, all of this is possible because it's built on that foundation of ontology, the substrate that rep that represents your organization and allows AIP to understand how your agents are deployed into your organization and how they should change over time.
