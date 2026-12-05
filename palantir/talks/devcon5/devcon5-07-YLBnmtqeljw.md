---
event: devcon5
index: 7
video_id: YLBnmtqeljw
title: "Product Launch: Mindkit | DevCon 5"
url: https://www.youtube.com/watch?v=YLBnmtqeljw
duration: 10:29
session_type: product-launch
speakers:
  - name: Ben
    role: works on AI across the US Government business
products: [AI Hivemind, Ontology, AIP Logic, AI FDE, Foundry]
organizations: []
summary: Ben presents AI Hivemind (session title "Mindkit"), a capability that dynamically creates swarms of agents on the fly, orchestrated through the Ontology, to solve complex problems. In a demo he plays a military operational planner responding to a natural disaster, where Hivemind frames the problem, generates ideas, spawns tailored critique and planning agents, and writes all work back to the Ontology. He explains the building blocks (AIP Logic functions on Automate conditions, deployed through Marketplace), the iterative "annealing" refinement process, and the hand-off of finished plans to AI FDE for execution.
keywords: [ai hivemind, mindkit, agent swarms, dynamic agents, ontology orchestration, aip logic, automate, annealing, critique agents, ai fde, operational planning, gantt chart, marketplace]
source: palantir/raw/talks/devcon5/transcripts/devcon5-07-YLBnmtqeljw.md
corrections: 5
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Mindkit | DevCon 5

## TL;DR
- AI Hivemind (listed as "Mindkit") lets users dynamically create agent swarms on the fly to solve complex enterprise problems.
- In the demo, Hivemind frames the problem, runs background asynchronous agents that generate ideas, then creates agent teams with prompts generated on the fly to critique, refine and write the plan.
- Agents can research across Ontology objects and the web, and can write and run code securely in the platform.
- Every agent writes its work back to the Ontology, so the problem, research, code, ideas and plan can be monitored in real time.
- It is built on existing primitives: AIP Logic functions running on Automate conditions, deployed through Marketplace.
- Quality improves through "annealing": iterative critique and refinement, with executive feedback stored in the Ontology and injected into future runs.
- Finished plans can be handed to AI FDE as a set of instructions to build the monitoring pipelines; the speaker says the capability is still in development.

## Outline
1. [00:00-00:56] Introduction and the four questions
2. [00:56-06:33] Demo: operational planning for a natural disaster
   2.1 [00:56-02:09] Problem statement and initial framing
   2.2 [02:09-03:26] Idea generation and feasibility work
   2.3 [03:26-04:39] Critique agents generated on the fly
   2.4 [04:39-05:31] Promoting an idea to a plan
   2.5 [05:31-06:01] Everything written back to the Ontology
   2.6 [06:01-06:33] Turning the plan into an executable Gantt chart
3. [06:33-10:14] How it works
   3.1 [06:33-07:51] Generating agents with AIP Logic
   3.2 [07:51-08:29] Skeptical, separated review of outputs
   3.3 [08:29-09:05] Annealing and compounding knowledge
   3.4 [09:05-09:41] Execution through AI FDE
4. [09:41-10:29] Closing

## Transcript

### [00:00-00:56] Introduction and the four questions

[00:00] **Ben:** Good morning everybody. My name is Ben. I work on AI across our US Government business, and I'd like to take a few minutes this morning and share with you one of the newer capabilities we've been developing. We call it AI Hivemind. It lets you, on the fly, dynamically create agent swarms to solve complex problems in your enterprise, your organization. So, let's take a look at what we mean by that.

[00:23] **Ben:** We're going to walk through a few different pieces here. How do you create agents on the fly? How does the Ontology actually orchestrate those to solve your problem? But not just how do you take their outputs, how do you refine them, improve them iteratively over time, in real time, not just "version one runs today, version two runs tomorrow," but doing that reactively in dynamic situations? How do those refinements ultimately improve the quality bar overall of the outputs that you're getting? And then finally, not just how do you come up with a plan to solve a problem, but does that compile in the real world? Can you actually go and execute that?

### [00:56-02:09] Demo: problem statement and initial framing

[00:56] **Ben:** So, I'm going to switch over to a demo now and show you what we mean here. In this example, I'm going to play the role of a military operational planner that's responding to a real-time crisis where a natural disaster has occurred and we need to come up with a plan in real time. I've given just a brief problem statement for that, just like you would start working with any other kind of system. However, we could start with real-time situation monitoring or a ticket queue in an enterprise, anything like that.

[01:27] **Ben:** As soon as we start here, Hivemind has done an initial problem framing, which you're seeing on the left-hand side. So, beyond just "there's a disaster that's happened, we need to respond to it, come up with an operational plan," what are the requirements for that? What are some constraints? Given the number of moving parts here, what are the risks, and how are we going to mitigate those? In the center of the screen there are a lot of things happening in the foreground, but also many different background asynchronous agents running on different conditions. One of those is coming up with different ideas to solve these. As you can see on the right-hand side, one of the ideas that came up was: if we need to get people out, maybe a hybrid option of railway evacuations and sea-based barges.

### [02:09-03:26] Idea generation and feasibility work

[02:09] **Ben:** We have agents in Hivemind write plans and then go and execute those. You can see some of the things it's asking for: it's going to do feasibility analysis, do some research, model some of the throughput for this, maybe simulate different options, and then come up with a plan. At any given time in Hivemind, we've got lots of different agents doing a lot of different work. Here you can see one of these ideas is being executed, but down here on the bottom right, all of these have already been completed as we were prepping this scenario.

[02:39] **Ben:** As soon as Hivemind creates an idea, or several different options for the planner, in this case I showed you there was one in the works for a rail-based operation, there's an aviation operation, a maritime operation. What these are is basically loose initial ways to solve this problem. So, how many ships do I need to get different people in and out? That idea is a good starting point, but it's not our finishing point. The way that we're going to improve that idea and make it something that we're ready to execute is by creating a team of agents, in the context of this idea and this problem set, to critique, refine and improve it. In the middle of the screen here, in red, you've seen the agents that Hivemind has created: one about logistics, one about risk or site selection, for example.

### [03:26-04:39] Critique agents generated on the fly

[03:26] **Ben:** Each of these agents has had its prompt generated on the fly by Hivemind, not just ahead of time. We don't always have a logistician, we don't always have an intelligence specialist or a medical specialist, for example. In every different idea and every different problem, the agents are uniquely tailored to that context. Their job is to write a critique of that specific idea. So again, this agent has been given the guidance to assess different sites for this operation, and it's been given a set of tools that it can optionally choose to use. It can do more research. Research can look like looking across different objects in your Ontology, going out and hitting the web, whatever the case may be. It can also write and execute code securely in the platform to help inform some of the quantitative reasoning about this problem.

[04:15] **Ben:** For example, in this case the agent decided to grab the coding tool, write a little script, and run it at the bottom right, and then we generated a little explanation of that and a visualization for the human planners to interact with.

[04:28] **Ben:** Each of these ideas in turn has that team of critique agents write their critiques and hand them off to the rest of the team to iteratively refine and improve on.

### [04:39-05:31] Promoting an idea to a plan

[04:39] **Ben:** Once an idea is ready to move on to a full-blown plan, the way Hivemind does that is very similar to the last stage. We say, "We've got an idea. It's ready to promote to a plan. Let's create the team of agents to task out to write different pieces of this plan." So, for example, again, we've got one around maritime shuttle operations, one around logistics. Each of these agents is then tasked with writing its piece of the plan.

[05:04] **Ben:** For example, if I take one of these, this is a facet or a piece of the plan, and it has additionally written its output. Then again, iteratively through the same process, we'll spin up a team of agents that will poke holes at that, refine it, and give it recommendations for improving. Again, they can use more tools if they'd like to, they can hit different pieces of the Ontology, and ultimately come up with that full-blown plan, which is what you're seeing in the center of the screen here.

### [05:31-06:01] Everything written back to the Ontology

[05:31] **Ben:** In Hivemind, we don't want our plans just to sit on the shelf and be theoretical things. Everything that we've shown so far is actually the plan. Because the Ontology has orchestrated this, every agent in the system has written its work back to the Ontology. Everything you're seeing here is all the work that's happened, and it will be monitored in real time. So, everything from your initial problem, all the research that was done, all the code that was written, all the ideas that were come up with, and finally our plan that's ready to execute.

### [06:01-06:33] Turning the plan into an executable Gantt chart

[06:01] **Ben:** Speaking of execution, this is software that is deployed around the world for different types of military operations. Here I've asked the agent to say, "Go grab that Hivemind plan that we just made and turn it into something I'm ready to go and execute."

[06:17] **Ben:** Now every asset, every phase of the operation, every different task that's been given is automatically parsed out into this Gantt chart here with different objectives, phases, etc. And we're ready to go and do this for real, to see if this works in the real world.

### [06:33-07:51] How it works: generating agents with AIP Logic

[06:33] **Ben:** Now, let's zoom back out, and this is Hivemind. Everything that I just showed you is built on the same primitives that you're used to: AIP Logic functions running on different Automate conditions, deployed through Marketplace, etc. This is a very complicated graph, so to take a step back, let's peel back the onion on some of the pieces that go into this, if we could pop back to the slides.

[06:54] **Ben:** One of the first principles we found here is being able to generate agents for different parts of this problem set. If we had tried to create all tens or even hundreds of agents that have contributed to solving that problem, it would take forever, we would never get it done, and we wouldn't get it right. What you're seeing here is, for example, at the proposal stage like I showed you, when we need to create the team that's going to write different pieces of this, this is a logic function that takes all the context so far in this problem set, and says, "Create this team of agents, give them the instructions they need, give them the tools that they need, give them the specific access to what they need to solve the problem, and then have them come up with their plans and execute those."

[07:37] **Ben:** So, all the same tooling you're used to, nothing super crazy under the hood. It does get quite complicated, but think of this as logic that runs on different Automate conditions as soon as objects are created, and those plans are created and executed.

### [07:51-08:29] Skeptical, separated review of outputs

[07:51] **Ben:** Next is not just taking those outputs for granted and saying, "Okay, great. I made an agent, it gave me an output," but actually being skeptical, separating the concerns between them, and giving them a specific, narrow lens to focus on.

[08:04] **Ben:** That's what you're seeing here. Given that I've got my initial V1 of my plan, I've got my team of agents, they're going and running, they give me suggestions, refinements, improvements, etc. Or they say, "This isn't ready to move forward." Kick that back, run V2, V3, V4, etc.

[08:18] **Ben:** That happens in multiple different stages. It doesn't have to be applied only within Hivemind; you can take that and apply it to different parts of your business. It's very configurable and flexible on different problem sets.

### [08:29-09:05] Annealing and compounding knowledge

[08:29] **Ben:** Overall, we refer to this process as annealing, or improving the quality of the outputs by iteratively improving and pressing on those, not just linearly running through a workflow. That's what you're seeing here. Version one of the proposal came in. We took it to the commander or to the executive. They had some feedback, they gave it to the agent. Now that feedback is injected into every single part of the plan, or part of the process, not just for that one run, but for every run in the future.

[08:58] **Ben:** We store those in the Ontology, and through that process we'll be injecting that compounding knowledge base.

### [09:05-09:41] Execution through AI FDE

[09:05] **Ben:** Finally, as I mentioned, execution. We don't want this to be a system that just comes up with good ideas and we don't know if they work or not.

[09:12] **Ben:** I showed you the example of Maverick [?] for the real world previously, but this is AI FDE. As soon as a Hivemind proposal is finished, we'll automatically generate a set of instructions for AI FDE, as a system of labor, to go and do work in the platform for you. That's what you're seeing here. Hivemind is finished with its plan, ready to hand off to FDE to go and code up, say, these operational intelligence monitoring pipelines, or the logistics supply chain monitoring pipeline, for example.

### [09:41-10:29] Closing

[09:41] **Ben:** With that, I want you to think of Hivemind as a few different things. It's a capability that's being developed. It's definitely not finished. Everywhere that we've deployed this in the real world, whether for hard engineering problems, planning problems, or investment decisions, we've come up with a new idea, not just from ourselves, but from people that have used it. They added something onto the left, took a piece out, applied that Lego brick in a different way, or customized something on the end. So, we also think of it as basically an encapsulation of the tradecraft that's been working in the field for pretty hard problems.

[10:14] **Ben:** As you get to build with this later today, I would love to see what you come up with. Think about this as a set of capabilities, a set of building blocks, and I would love your creative application on where to take it next. Thanks.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Capability name | AI Hivemind (session title "Mindkit") | 00:00 |
| Demo scenario | Military operational planner responding to a natural disaster | 00:56 |
| Example idea | Hybrid railway evacuation and sea-based barges | 01:27 |
| Underlying primitives | AIP Logic functions on Automate conditions, deployed through Marketplace | 06:33 |
| Refinement process | "Annealing": iterative critique, with executive feedback stored in the Ontology for all future runs | 08:29 |
| Execution hand-off | Plan converted to instructions for AI FDE | 09:12 |
| Maturity | "Definitely not finished"; deployed in real-world engineering, planning and investment decisions | 09:41 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:23 | ontology | Ontology | high | Canonical product name |
| 06:33 | AIP logic functions | AIP Logic functions | high | Canonical product name |
| 09:12 | AiFDE | AI FDE | high | Canonical product name |
| 09:12 | Maverick | Maverick [?] | low | Unclear referent (possibly a product or earlier demo name); raw wording kept |
| 03:26-04:15 | overlapping lines at 03:50 and 07:40 | merged into one copy | high | Duplicate chunk-overlap text removed; mixed timestamp styles normalized |
