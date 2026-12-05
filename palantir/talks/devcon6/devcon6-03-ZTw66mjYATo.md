---
event: devcon6
index: 3
video_id: ZTw66mjYATo
title: "Product Launch: Agent Infrastructure Layer: Orchestrator | DevCon 6"
url: https://www.youtube.com/watch?v=ZTw66mjYATo
duration: 17:30
session_type: product-launch
speakers:
  - name: Dan Becker
products: [Orchestrator, Foundry, Cordite, Ontology, Palantir]
organizations: []
summary: Dan Becker launches Orchestrator, the durable-execution infrastructure layer of the Agent Stack. He builds a patient discharge agent and shows how it fails in production: lost state, non-deterministic context variables, duplicate side effects, inability to wait, and no replay. Orchestrator fixes these with two SDK methods, orchestrator.run (a durable ledger with exactly-once execution) and orchestrator.signal (suspension with no resources held). He covers microVM isolation, sub-agent orchestration, security and the architecture (queue, event loop, Cordite, signal services), then runs a TypeScript demo.
keywords: [orchestrator, durable execution, ledger, suspension, signals, idempotency, microvm, cordite, sub-agents, trust, patient discharge, ontology, agent infrastructure]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-03-ZTw66mjYATo.md
corrections: 7
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Agent Infrastructure Layer: Orchestrator | DevCon 6

## TL;DR
- The bottleneck for an agent's usefulness today is often not intelligence but trust.
- A simple patient discharge agent still has major production issues: it crashes, loses memory, re-executes with different context values, duplicates side effects, cannot wait, and cannot be replayed.
- Orchestrator wraps agent steps in orchestrator.run, recorded once in a durable ledger and replayed on re-invocation; idempotency keys give exactly-once execution.
- orchestrator.signal lets an agent suspend entirely (no memory, CPU, disk or VM) and resume in a new microVM when the signal completes, making waiting essentially free.
- Orchestrator also covers microVM kernel-level isolation, sub-agent orchestration, Foundry security controls and observability at scale.
- Architecture: request queue (back pressure), event loop, Cordite service managing microVMs, ledger, and signal services.

## Outline
1. [00:00-01:22] Introduction and context for production agents
2. [01:16-02:11] The example: a patient discharge agent
3. [02:11-05:37] Why agents fail in production
   3.1 [02:11-03:55] Detecting failure, lost memory and context variable drift
   3.2 [04:00-04:27] Duplicate side effects
   3.3 [04:27-05:04] Agents cannot wait
   3.4 [05:04-05:37] Replay is hard
4. [05:37-07:03] Trust as the bottleneck
5. [07:03-10:23] Orchestrator: orchestrator.run and orchestrator.signal
   5.1 [07:03-07:51] SDK and the ledger
   5.2 [07:51-09:15] Rehydration and exactly-once execution
   5.3 [09:15-10:23] Suspension
6. [10:23-11:37] Other problems: isolation, sub-agents, security, observability
7. [11:37-13:32] Architecture
8. [13:32-17:01] Demo in TypeScript
9. [17:01-17:30] Closing

## Transcript

### [00:00-01:22] Introduction and context for production agents
[00:00] **Dan Becker:** Welcome, everyone. So, I'm going to use this session to expand a little bit on what Ankit just mentioned, in particular about how to build production agents at scale, as it relates to the infrastructure layer. I want to show you how Orchestrator, our new product that we're launching, lays the foundation for building agents that you can trust.

[00:20] **Dan Becker:** Everyone here has probably seen a dozen demo-ware agents that seemingly tackle some interesting business problem or valuable workflow. But in reality, those agents almost always fail when you put them in production. To see why that is, I want us to walk through building an agent from scratch and then look at all the ways in which that agent can fail, before showing how Orchestrator, the new product we're launching, actually solves these problems. I'll then tie it all together with a demo at the end, where we can see this running on our DevCon stack [?].

[00:49] **Dan Becker:** Before I build this agent, I want to talk about how these agents don't exist in a vacuum. They exist as part of a broader context, in part of your organization, which has a lot of data integrations, processes, complex workflows, etc. So, all the problems I'm going to show you for a single agent get even more difficult to reason about and more challenging when these agents start interacting with each other and with the rest of your organization.

### [01:16-02:11] The example: a patient discharge agent
[01:16] **Dan Becker:** With that in mind, the agent we're going to build today is a patient discharge agent that's responsible for coming up with a discharge plan for a patient before they leave the hospital. What does this look like? This agent works by taking in a patient identifier, getting some context from the current day, and then passing it off to an agentic loop to call some tools and draft a discharge plan, before finally awaiting a doctor sign-off before executing some real-world effects: sending off to a pharmacy and billing the insurance. It's pretty simple. Despite this agent being simple, it already has a large number of major issues that might not be obvious. That's because when you run this agent in production, it's only a matter of time until it crashes. And this could be from the process dying, a node upgrading, an out-of-memory issue, model failure, model provider outage. There's a million reasons why your agent might fail, and it will eventually fail.

### [02:11-05:37] Why agents fail in production
[02:11] **Dan Becker:** The first problem is that we need to detect that the agent failed, and that itself isn't that easy, especially when you have thousands of these running in parallel across your organization. My colleague later today is going to talk about how we tackled that problem, so I'm not going to touch on it right now. But let's say, for the purpose of this discussion, we do discover that the agent failed. It's unacceptable for us to just let that be. We need this to succeed eventually, because we need to make sure this patient gets their prescriptions, and we need to make sure their insurance gets billed.

[02:42] **Dan Becker:** So, let's do the naive thing that we want to do as a software engineer, which is turn it off and turn it back on again, right? Restart the process. Well, the first problem we run into if we restart it is that the agent has no memory. If the agent's data is only stored locally, then when you restart the process, it'll be gone, and that's a problem. You can't resume anything. So, the naive solution here would be to take the agent's conversation history and maybe store it to disk or a durable store like S3. But this actually is not sufficient, because when this agent re-executes, even if you store the model's conversation history, you're not going to have the stored results of these contextual variables. To make that concrete, let's take this "since" variable here. If I ran the agent initially at, let's say, 11:58 p.m. on a Tuesday, and then it crashes, and I rerun it at 12:02 a.m., just four minutes later, on a Wednesday, that variable is going to propagate into these tool calls and resolve to different values. So, the fetch labs call on the first run would return Tuesday's labs. The fetch labs call on the next run would return Wednesday's labs. This leads to non-deterministic behavior in your agent that can be really hard to reason about and causes a lot of problems.

[04:00] **Dan Becker:** The next problem we run into is that restarting an agent can lead to duplicate side effects in the real world. Agents are only useful if they're doing something, and you don't want that thing to happen more than once. You don't want to send a prescription to the pharmacy twice, and you don't want to double bill a patient's insurance. And it's not just the functions you see on screen here that might double execute, it's also the functions in the tool calls that might double execute. So we have to find a way to handle that as well.

[04:27] **Dan Becker:** A third problem is that these agents can't wait, but you need them to. There's a lot of human interaction in real agent workflows. In this case, we need a doctor to sign off before we send a prescription to a pharmacy. We need to make sure that prescription is valid for that patient. Keeping a long-lived process open, doing the naive thing and just having your agent running somewhere, lends itself to running into any of the problems I mentioned earlier around out-of-memory issues, node restarts, upgrades, etc. On top of that, if you have thousands of these agents running, that's incurring a lot of compute costs. It starts adding up.

[05:04] **Dan Becker:** Then another problem is that you can't easily replay agents. If you have a bug in a service or an API, the naive thing to do would be to hit it again with the input that caused the bug and try to recreate the scenario, to debug it. You can't really do that for agents, because the world has moved on, time has moved forward, side effects have happened. Maybe this person has a new allergy and the check-allergies tool call resolves to something else than it did the first time. It adds too many variables to be able to easily figure out what happened in the debugging process for these agents.

### [05:37-07:03] Trust as the bottleneck
[05:37] **Dan Becker:** This highlights one of the central tensions you face when building agents, which is that the more capabilities and access an agent has, the more powerful it is and the more business value you can achieve. But that also leads to more complicated and dangerous failure modes for that agent. And this reveals a key insight about agents themselves, which is that the bottleneck for an agent's usefulness today is often not intelligence. It is trust.

[06:05] **Dan Becker:** Every AI company in the world right now is spending breathtaking amounts of money making their models smarter, and it's working. The models are getting smarter. But the difference between the current world and a world in which agents accomplish real work is not intelligence. It's that we trust those agents to be able to safely complete that work. Because when an agent fails, those failures can have real-world consequences, whether it's our patient getting their medication multiple times, or duplicate database writes leading to database corruption, or double billing for a purchase. There are many examples of how agents' interactions with the world are dangerous and need to be trustworthy for us to rely on them. And these actions impact the real world, and they can't be undone.

[06:48] **Dan Becker:** Making agents trustworthy enough to put in production is a problem we've been solving at Palantir for years now, across many agents and many customer use cases. And I want to show now how we've codified a lot of those learnings into our new product called Orchestrator.

### [07:03-10:23] Orchestrator: orchestrator.run and orchestrator.signal
[07:03] **Dan Becker:** Here's the same discharge agent that I showed earlier, except this time we've made it durable by wrapping it in our new Orchestrator SDK. By introducing only two methods, orchestrator.run and orchestrator.signal, we're able to solve all the problems that I mentioned earlier and a few more that I'll talk about in a second. The way that it works is like this: wrapping each step in orchestrator.run causes the operation to be executed once, and then recorded into the Orchestrator service's ledger. This ledger is durably stored so that you don't need to worry about it going away if the agent fails or restarts. On every later re-invocation, we replay that recorded result from the ledger instead of re-executing the code directly. The doctor's sign-off I'll talk about in a second, but that's now replaced with orchestrator.signal, and I'll explain how that works in a couple of slides.

[07:51] **Dan Becker:** Here, you can see a simplified view of the Orchestrator ledger for a successful agent run. The first ledger entry has the value of the day, and it resolves to a specific date. The second and third show actual tool calls the agent made, and then the fourth shows the actual result of the discharge plan from the agent loop itself. The fifth and sixth, finally, show the side effects that the agent took, in this case sending meds to the pharmacy and billing the insurance. This ledger allows us to resume agents after failure or suspension by rehydrating the agent's execution state from the ledger.

[08:28] **Dan Becker:** Let's see what this looks like in practice. Imagine that we have a similar failure as before. The agent crashes, only this time it's backed by Orchestrator. On reinvocation, the function reruns top to bottom, but every finished orchestrator.run call short-circuits. It returns the recorded result that we stored in the ledger and rehydrates the variable in code with that value. So, the date replays to the exact same day that it ran the first time. The agent loop had already completed before the crash, so we can skip computing that result entirely, saving us model tokens and time. And critically, the medication order does not fire a second time, regardless of when the crash occurred, because we're able to store the execution attempt, plus an idempotency key, in the ledger to ensure that we get exactly-once execution.

[09:15] **Dan Becker:** Once you realize that restarting agents is safe, you realize that you can build agents that can stop. The way this works is that the orchestrator.signal method allows these processes to check if a signal has been completed, and if it hasn't, allows the agent to suspend. Suspend here means that the process is entirely torn down. It has no memory, no CPU, no disk. It does not exist anywhere except in the ledger. It therefore costs nothing, which is great. When the doctor approves, whether that's minutes, hours, or days later, the signal is written into the ledger, and Orchestrator will spin up a new microVM, reinvoke the agent and rehydrate it with the existing state, plus the information completed from the signal, thus resuming where it left off. This makes waiting essentially free. You can have thousands of agents suspended for basically an unbounded amount of time without incurring any costs, or having to manage their lifecycle, and you don't have to deal with out-of-memory issues, node restarts, failures, and so on, all the things I mentioned earlier.

### [10:23-11:37] Other problems: isolation, sub-agents, security, observability
[10:23] **Dan Becker:** To recap, the four problems we introduced in our basic agent are all fixed, but to be clear, those are not the only problems you'll face when running an agent in production. There's a lot more under the surface that I'm just going to mention briefly. Isolation: agents executing code is inherently dangerous, but also extremely powerful. MicroVMs provide kernel-level isolation, preventing malicious code execution, so we run all of our agents in these microVMs. Sub-agent orchestration: all the problems I mentioned before get even more challenging when you have agents calling agents and creating a large execution graph that can be tens or hundreds of agents deep. If you have things like failures, retries and cancellations, you need to be able to propagate them through the entire graph and manage the lifecycles of these agents together as a collective. Security: security is one of our principles in Foundry, and so we have very sophisticated security controls for our agents, to gate what kind of resources they can have access to, and permissioning models for restricting how and what agents can interact with in your platform. And then observability at scale: my colleague Chris [?] is going to talk about this later, so I'm not going to talk about it now, but suffice it to say that observability is very important as well.

### [11:37-13:32] Architecture
[11:37] **Dan Becker:** I want to show a simplified diagram of how these pieces fit together so you can see a little bit of the architecture. Starting from left to right, when an agent execution request enters Orchestrator, we put it into a queue, and this queue allows us to support things like back pressure. So, if there's a model provider outage or you're at token limits, we can hold the work and execution requests in the queue and wait for those resources to become available.

[12:00] **Dan Becker:** When they do become available, we pull the request off in our event loop and we then call our Cordite service, which is what manages our microVMs, to spin up a new microVM, and we start running the agent. The agent is then free to make tool calls, execute code inline, call sub-agents, etc., and continue running until it hits a suspension point. When it hits a suspension point, it shuts down entirely and exists only in the ledger at this point in Orchestrator, and will wait for some signal service to complete a signal telling it to rehydrate, or spin up. An example of the signal services could be an LLM call completion, a user approval like we showed in the demo earlier, Ontology object additions or removals, timers, webhooks, etc. Basically, any real-world event that you would want to trigger an action can have a signal completion event that models it and allows you to spin your agent back up from it. When the signal is completed, we rehydrate the agent using the ledger plus the signal data to resume where it left off and continue its execution.

[13:08] **Dan Becker:** All of this complexity in this diagram gets distilled down into two simple methods: orchestrator.run for durable execution and orchestrator.signal for enabling agents that can suspend. This reflects one of the key design goals in Foundry, which is to abstract away the complex infrastructure concerns so that developers can focus on building against their business outcomes directly.

### [13:32-17:01] Demo in TypeScript
[13:32] **Dan Becker:** With that, let's look at some actual agent code running on a Palantir stack to show you how this looks in real life.

[13:58] **Dan Becker:** Great. Here is the TypeScript version of the code we just showed. You can see that we have this orchestrator context, which is our Orchestrator SDK. We then have the computation of the since variable, which is one of the variables that had a bug in it that we showed earlier. We then load a patient from the Ontology, before finally sending the patient information plus a handful of tool calls into this agent run loop, which computes the plan. Then we wait for that clinician sign-off before executing the side effects for this discharge plan: sending the medications to the pharmacy and billing the insurance.

[14:38] **Dan Becker:** What does it look like when we run it? If we come over here, we take a new, notional patient and hit execute, you can see it going through the various steps of this agent. It's resolving the admission date, it's fetching the patient record, which is the Ontology lookup. Here it is calling the different tools, and here it is getting the results from these tools. Then we see that one of our tool calls has an approval process in it. I'll talk about that in a second, but first I want to dive into this technical details tab we added, which shows what this ledger actually looks like. We can see all of these task completions. These all represent different orchestrator.run calls. Each one of them durably stores the actual resolution of that run call. So, if we were to fail, we could rehydrate using this Orchestrator ledger for this particular patient discharge.

[15:26] **Dan Becker:** The next thing I want to highlight is that we have this tool call here called fetchExternalRecords, and here's what that code looks like. The interesting thing is that getting the agent to suspend is as simple as adding this orchestrator.signal method and providing a few fields to fill it out. From there, you have the ability to prevent the execution of this tool, because this is an external database manipulation tool, as an example. You're going to want to gate it on a user sign-off before you execute the logic for this tool.

[16:00] **Dan Becker:** Flipping back to our demo, before I hit "Grant Access," this process is currently suspended. I want to re-highlight that that means this isn't running anywhere: there's no memory, no CPU, there's nothing, there's no VM associated with this right now. As soon as I hit "Grant Access," it's going to spin up a new microVM, rehydrate from scratch, and proceed to generating the discharge plan. You can see it kicked off. There we go. Now we have a plan. This looks pretty good to me. And we have a bill for the insurance, looks great. This corresponds in code, just to circle back to it, to the orchestrator.signal here, which is waiting on clinician sign-off on the final plan. If I hit approve and sign off, you'll see that it moves forward to fulfilling the side effects of this execution, so it's going to dispatch to the pharmacy, and it's going to send the invoice to the insurance company, thus completing this agent loop.

### [17:01-17:30] Closing
[17:01] **Dan Becker:** To circle back to where we started, the bottleneck for this agent was not intelligence. There are plenty of models out there smart enough today to draft discharge plans. It was trust. This is just one example, this agent. The same foundational primitives of suspension, durability, and isolation can be used to take any high-stakes agent and make it something you can trust with real-world data, with real-world customers, and real-world consequences. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Example agent | patient discharge agent (patient ID, agent loop, doctor sign-off, pharmacy and insurance billing) | 01:16 |
| Clock-drift example | run at 11:58 p.m. Tuesday, rerun at 12:02 a.m. Wednesday (four minutes later) returns different labs | 03:29 |
| Orchestrator SDK methods | orchestrator.run, orchestrator.signal | 07:11 |
| Ledger in example | six entries: day value, two tool calls, discharge plan, pharmacy order, insurance billing | 07:51 |
| Exactly-once execution | execution attempt plus idempotency key stored in the ledger | 09:02 |
| Suspended agent resource use | no memory, no CPU, no disk | 09:37 |
| Isolation | microVMs with kernel-level isolation | 10:43 |
| Sub-agent graphs | can be tens or hundreds of agents deep | 10:50 |
| Microvm management | Cordite service | 12:00 |
| Signal examples | LLM call completion, user approval, Ontology object changes, timers, webhooks | 12:35 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:47 | our DevCon stack | our DevCon stack [?] | low | possibly "Palantir stack"; kept raw |
| 03:08 | S3 | S3 | high | verified plausible, no change |
| 07:20 | the Orchestrator Service's ledger | the Orchestrator service's ledger | high | case |
| 09:52 | microVM | microVM | high | consistent spelling across file |
| 11:28 | Jag- or Chris | Chris [?] | low | speaker self-corrects; name uncertain |
| 12:00 | Cordite | Cordite | high | canonical product name; verified by context |
| 07:40-11:40 | overlapping segment | merged with the 07:40 and 11:30 passages | high | duplicate overlap removed, one copy kept |
