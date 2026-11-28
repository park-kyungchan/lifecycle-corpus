# Product Launch: Agent Infrastructure Layer: Orchestrator | DevCon 6

- **Event**: `devcon6` (#3)
- **URL**: https://www.youtube.com/watch?v=ZTw66mjYATo
- **Duration**: `17:30` (`1050`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=5`, `input_tokens=99605`, `output_tokens=6132`)

---

Here is a complete, verbatim transcript of the speech in the provided video segment, with corresponding timestamps:

[00:00] **Dan Becker**: Welcome, everyone.  
[00:02] So, I'm going to use this session to kind of expand a little bit on what Ankit just mentioned.  
[00:06] In particular, about how to build production agents at scale,  
[00:10] as it relates to the infrastructure layer.  
[00:13] So, I want to show you how Orchestrator, our new product that we're launching,  
[00:16] lays the foundation for building agents that you can trust.  
[00:20] So, everyone here has probably seen a dozen demo-ware agents  
[00:24] that seemingly tackle some interesting business problem or valuable workflow.  
[00:27] But in reality, those agents almost always fail when you put them in production.  
[00:32] But to see why that is, I actually want us to walk through building an agent from scratch  
[00:36] and then look at all the ways in which that agent can fail  
[00:39] before showing how Orchestrator, the new product we're launching,  
[00:43] actually solved these problems.  
[00:45] I'll then tie it all together with a demo at the end,  
[00:47] where we can actually see this running on our DevCon stack.  
[00:49] But before I build this agent, I kind of want to talk about how  
[00:53] these agents don't exist in a vacuum.  
[00:55] They They exist as part of a broader context,  
[00:57] in part of your organization,  
[00:59] which has a lot of integra— data integrations, processes,  
[01:03] complex workflows, etc.  
[01:06] So, all the problems I'm going to show you for a single agent get even more difficult to reason about  
[01:10] and more challenging  
[01:12] when these agents start interacting with each other in the rest of your organization.  
[01:16] So, with that in mind, the pi— agent we're going to build today  
[01:20] is a patient discharge agent,  
[01:22] that's responsible for coming up with a discharge plan for a patient before they leave the hospital.  
[01:26] So, what does this look like?  
[01:28] Uh this agent works by taking in a patient identifier,  
[01:31] getting some context from the current day,  
[01:33] and then passing it off to an agentic loop  
[01:36] to actually call some tools and draft a discharge plan,  
[01:39] before finally awaiting for a doctor sign off before executing  
[01:43] uh some real-world effects of sending off to a pharmacy and billing the insurance.  
[01:47] It's pretty simple.  
[01:48] Despite this agent being simple,  
[01:50] it already has a large number of major issues that might not be obvious.  
[01:54] Uh that's because when you run this agent in production,  
[01:57] it's only a matter of time until it crashes.  
[02:00] And this could be from the process dying,  
[02:02] a node upgrading, out of memory issue,  
[02:05] model failure, model provider outage.  
[02:07] There's a million reasons why your agent might fail and it will eventually fail.  
[02:11] And the first problem is actually that  
[02:13] we need to detect that the agent failed,  
[02:15] and that itself isn't that easy, especially when you have thousands of these running in parallel across your organization.  
[02:20] And uh my colleague later today is going to talk about how we chal— tackled that problem, so I'm not going to touch on it right now.  
[02:26] But,  
[02:26] let's say, for the purpose of this discussion,  
[02:28] we do discover that the agent failed.  
[02:31] It's unacceptable for us to like just let that be. We need this to succeed eventually,  
[02:36] because we need to make sure this patient gets their prescriptions, we need to make sure their insurance gets billed.  
[02:41] Um  
[02:42] So, let's do the naive thing that we want to do as a software engineer, which is:  
[02:45] turn it off and turn it back on again, right? Restart the process.  
[02:49] Well, the first problem we run into if we restart it is that  
[02:53] the agent has no memory.  
[02:55] Uh if the date the agent's data is only stored locally, then when you restart the process,  
[02:59] it'll be gone,  
[03:00] and uh  
[03:01] that's kind of a problem, right? You can't resume anything.  
[03:03] So, the naive solution here would be to take the agent's conversation history,  
[03:08] uh maybe store it to disk or a durable store like S3.  
[03:13] But this actually is not sufficient,  
[03:15] because  
[03:16] when this agent re-executes,  
[03:18] even if the model stores the con— even if you store the model's conversation history,  
[03:21] you're actually not going to have  
[03:24] the stored results of these contextual variables. So,  
[03:27] to make that concrete,  
[03:29] let's take this "since" variable here.  
[03:31] If I ran the agent initially at,  
[03:33] let's say, 11:58 p.m. on a Tuesday,  
[03:36] uh and then it crashes,  
[03:37] and I rerun it at 12:02 a.m., just four minutes later,  
[03:40] on a Wednesday,  
[03:42] that variable is actually going to propagate into these tool calls  
[03:45] and resolve to different values. So, the fetch labs call on the first run  
[03:48] would return Tuesday's labs.  
[03:50] The fetch labs call on the next run would return Wednesday's labs.  
[03:54] This leads to  
[03:55] non-deterministic behavior in your agent that can be really hard to reason about and causes a lot of problems.
[04:00] So the next problem we run into is that these agents Restarting an agent can lead to duplicate side effects in the real world, right? Like agents are only useful if they're doing something, and you don't want that thing to happen more than once. Like you don't want to send a prescription to the pharmacy twice, you don't want to double bill a patient's insurance.  
[04:17] And it's not just the functions you see on screen here that might double execute, it's also the functions in the tool calls that might double execute. And so we have to find a way to like handle that as well.  
[04:27] And then a third problem is that uh these agents can't wait, but you kind of need them to, right? Like there's a lot of human interaction in in real agent workflows. Like in this case, we need a doctor to sign off before we uh send a prescription to a pharmacy. We need to make sure that prescription is valid for that patient.  
[04:44] And keeping a long-lived process open, like doing the naive thing and just having your agent running somewhere, lends itself to running into any of the problems I mentioned earlier around out of memory issues, node restarts, upgrades, et cetera.  
[04:57] And so, and on top of that, there's also the problem of like if you have thousands of these agents running, that's incurring a lot of compute costs. It starts adding up.  
[05:04] And then another problem is that you can't easily replay agents. So if you have a bug in a service or an API, the naive thing to do would be, oh, I want to hit it again with the thing that caused the bug and try to recreate the scenario, to try to debug it, basically. Uh you can't really do that for agents because the world's moved on, time has moved forward, side effects have happened. Maybe this person has a new allergy and the check allergies tool call resolves something else than it did the first time. It It adds too many variables in here to be able to uh easily figure out what happened in the debugging process for these agents.  
[05:37] So this highlights one of the central tensions you face when building agents, which is that the more capabilities and access an agent has, the more powerful it is and the more business value you can achieve. But that also leads to more complicated and dangerous failure modes for that agent.  
[05:54] And this reveals a key insight about agents themselves, which is that the bottleneck for an agent's usefulness today is often not intelligence.  
[06:03] It is trust.  
[06:05] Every AI company in the world right now is spending breathtaking amounts of money making their models smarter, and it's working. The models are getting smarter. But the difference between the current world in a world in which agents accomplish real work is not intelligence. It's that we trust those agents to be able to safely complete that work.  
[06:23] Because when an agent fails, those failures can have real-world consequences, whether it's our patient getting to their medication multiple times, or duplicate database rights leading to database corruption, double billing for a purchase. There's many examples of how the agent in interactions with the world are dangerous and need to be uh need to be trustworthy for us to rely on them.  
[06:44] And these actions impact the real world, and they they can't be undone.  
[06:48] So, making agents trustworthy enough to put in production is a problem we've been solving at Palantir for years now, across many agents and many customer use cases. And I want to show now how we've codified a lot of those learnings into our new product called Orchestrator.  
[07:03] So, here's the same discharge agent that I showed earlier. Except for this time, we've made it durable by wrapping it in our new Orchestrator SDK.  
[07:11] So, by introducing only two methods, orchestrator.run and orchestrator.signal, we're able to save solve all the problems that I mentioned earlier and a few more that I'll talk about in a second.  
[07:20] And the way that it works is like this: Wrapping each step in orchestrator.run causes the operation to be executed once, and then recorded into the Orchestrator Service's ledger.  
[07:30] This ledger is durably stored so that you don't need to worry about it going away if the agent fails or restarts.  
[07:36] On every later re-invocation, we replay that recorded result from the ledger instead of re-executing the code directly.  
[07:43] And the doctor's sign off I'll talk about in a second, but that's now replaced with that orchestrator's signal, and I'll explain how that works in a couple slides.  
[07:50] So,

<!-- segment 07:40-11:40 (untrimmed overlap) -->
Below is a verbatim transcript of the speech in the designated video segment:

[07:40] here, instead of re-executing the code directly. [07:43] And the doctor sign off, I'll talk about in a second, but that's now replaced with our orchestrator signal and I'll explain how that works in a couple slides. [07:50] So, [07:51] here, you can see an actually simplified view of the orchestrator ledger for a successful agent run. [07:57] You can see that the first ledger entry [07:59] uh has the value of day and it actually resolves to a specific date. The second and third show actual tool calls the agent made [08:06] uh, and then the fourth shows the actual result of the discharge plan from the agent loop itself. [08:11] The fifth and sixth, finally, show the side effects that the agent in took, in this case uh sending meds to the phar- pharmacy and billing the insurance. [08:19] So, [08:20] this ledger allows us to resume agents after failure or suspension by rehydrating the ex- agent's execution state from the ledger. [08:28] So, let's see what this looks like in practice. [08:30] Imagine that we have a similar failure as before. [08:33] The agent crashes. [08:34] Only this time it's backed by orchestrator. [08:37] On reinvocation, the function reruns top-to-bottom. [08:40] But every finished orchestrator.run call short circuits. [08:44] It returns the recorded result that we stored in the ledger and rehydrates the variable in code with that value. [08:50] So, the date replays to the exact same day that it ran the first time. [08:54] The agent loop has already completed before the crash, so we can actually skip computing that result entirely, saving us model tokens and time. [09:02] Um, and critically, the medication order does not fire a second time, regardless of when the crash occurred, because we're able to store the execution attempt, plus an idempotency key in the ledger to be able to ensure that we get exactly once execution. [09:15] And once you realize that restarting agents is safe, [09:18] you realize that you can build agents that can stop. [09:24] And so, the way that this works is that um, [09:28] the orchestrator.signal method allows these processes to check if a signal's been completed, [09:34] and if it hasn't, allows the agent to suspend. [09:37] And suspend here means that the process is entirely torn down. It has no memory, no CPU, no disk. It's- does not exist anywhere except for in the ledger, basically. [09:46] And uh, [09:47] it therefore costs nothing, which is great. [09:49] Uh, so when the doctor approves, whether that's minutes, [09:52] hours, or days later, uh the signal is written into the ledger, and orchestrator will spin up a new microVM, uh reinvoke the agent and rehydrate it with the existing state, plus the information completed from the signal. [10:05] Thus, resuming where it left off. [10:07] And this makes waiting essentially free. And so you can have thousands of agents suspended for basically an unbounded amount of time uh without incurring any costs, or having to manage their lifecycle, and don't have to deal with the like out of memory issues, node restarts, failures, et cetera, all the things I mentioned earlier. [10:23] So, to recap, [10:25] the four problems we introduced in our basic agent are all fixed, [10:28] but to be clear, those are not the only problems you'll face when running an agent in production. There's actually a lot more under the surface that I'm just going to mention briefly. Um, so isolation: [10:38] Agents executing code is inherently dangerous, [10:41] but also extremely powerful. [10:43] MicroVMs provide kernel-level isolation, [10:45] pre- preventing malicious code execution. So we run all of our agents in these microVMs. [10:50] Uh sub-agent orchestration: So all the problems I mentioned before get even more challenging when you have agents calling agents and essentially creating a large execution graph that can be tens or hundreds of agents deep. And so if you have things like failures, retries, cancellations, you need to be able to propagate that through the entire graph and manage these life cycles of these agents kind of together as a collective. [11:11] Security: So security is one of our uh principles at in Foundry and so we obviously have uh very sophisticated security controls for our agents, to gate what kind of resources they can have access to and permissioning models for restricting how and what agents can uh interact with in your pla- in your platform. [11:27] And then observability at scale: [11:28] So my colleague Jag- or Chris is going to talk about this later, so I'm not going to talk about it now. Uh but sufficed it to say, that observability's very important as well. [11:37] So, [11:38] I want to show a simplified diagram of how
[11:30] **Speaker:** talk about this later, so I'm not going to talk about it now. Uh but suffice it to say that observability is very important as well.  

[11:37] So, I want to show a simplified diagram of how these pieces fit together so you can kind of see a little bit of the architecture.  

[11:44] So, starting from left to right, when an agent execution request enters Orchestrator, we put it into a queue and this queue allows us to uh support things like back pressure. So, if you're if there's a model provider outage or you're at token limits, we can actually hold the work and execution requests in the queue and wait for those resources to become available.  

[12:00] When they do become available, we pull it off in our event loop and we then call our Cordite service, which is what manages our microVMs, to spin us up basically a new microVM and we start running the agent.  

[12:11] The agent is then free to make tool calls to uh execute code in line, call sub-agents, etc. and continue kind of running until it hits a suspension point.  

[12:20] When it hits a suspension point, it actually shuts down entirely and uh exists only in the ledger at this point in Orchestrator and will wait for some signal service to complete a signal telling it to rehydrate or to spin up, basically.  

[12:35] Uh an example of the signal services could be like an LLM call completion, a user approval like we showed in the demo earlier, ontology object additions or move uh or removals,  

[12:45] timers, webhooks, etc. Basically, any real-world event that you would want to trigger an action can have a signal completion event that models it and uh allows you to re-spin up your agent from it.  

[12:57] So,  

[12:59] and then, so when the signal's completed, we then rehydrate the agent using the ledger plus the signal data to kind of resume where it left off and continue its execution.  

[13:08] So, all of this complexity in this diagram gets distilled down into two simple methods:  

[13:15] orchestrator.run for durable execution and orchestrator.signal for enabling agents that can suspend.  

[13:22] And this reflects one of the key design goals in Foundry, which is to abstra- abstract away the complex infrastructure concerns to allow developers to be able to focus on building against their business outcomes directly.  

[13:32] So, with that, let's look at some actual agent code running on a Palantir stack to show you how this looks in real life.  

[13:58] Great. So, here is the TypeScript version of the code we just showed. You can see that we have this orchestrator context, um, which is our Orchestrator SDK.  

[14:07] We then have a uh our computing the since variable, which is one of the uh variables that had a bug in it that we showed earlier. We then load a patient from the ontology, uh, before finally sending the patient information plus a handful of tool calls into this agent running loop,  

[14:24] which actually computes the plan. Uh, and then we finally wait that clinician sign off before diving into actually executing the side effects for this discharge plan. So, sending the medications to the pharmacy and, uh, billing the insurance agent.  

[14:38] So, what does it actually look like when we run it? Well, if we come over here, we take a new patient, notional patient, we hit execution, you can actually see it going through the various steps of this agent. It's resolving the admissions date, it's fetching the patient record,  

[14:51] uh, that's the ontology look up. Here is calling the different tools.  

[14:55] And here, it's actually getting the results from these tools. Uh, and then we actually see that one of our tool calls has a approval process in it. So, I'll talk about that in a second, but first I just want to dive into this technical details tab we added, which shows what this ledger actually looks like.  

[15:08] So, we can see all of these like task completions. These all represent different orchestrator.run calls.  

[15:14] And each one of them stores durably the actual resolution of that run call. And so, if we were to fail, then we could rehydrate using this Orchestrator ledger for this particular patient discharge.  

[15:26] And so, the next thing I want to highlight is that, um, we actually
[15:30] we actually have this tool call here called fetchExternalRecords. And so, here's what that code looks like.  
[15:35] And the kind of interesting thing is that getting orchestrator or getting the the agent to suspend is as simple as just adding in this orchestrator.signal method,  
[15:43] and then kind of providing a few fields to fill it out.  
[15:46] And then, from there, you actually have the ability to prevent the execution of this tool, because this is like an external like database manipulation tool, as an example.  
[15:53] So, you're going to want to gate it the approval on a user sign-off before you actually execute the logic for this tool.  
[16:00] So, flipping back to our demo, if I hit "Grant Access"—actually, before I get there,  
[16:06] so this process is currently suspended. And I just want to re-highlight that that means this isn't running anywhere, it's not running on any  
[16:11] there's no memory, no CPU, there's nothing, there's no VM associated with this right now.  
[16:16] And as soon as I hit "Grant Access," it's actually going to spin up a new microVM, rehydrate from scratch, and actually proceed to generating the discharge plan.  
[16:25] And so, you can kind of see it kicked off. There we go.  
[16:28] Now we have a plan.  
[16:30] This looks pretty good to me.  
[16:32] And we have a bill for the insurance, looks great.  
[16:35] And so, this kind of corresponds in code, just to circle back to it,  
[16:38] to the  
[16:40] orchestrator.signal here, which is waiting clinician sign-off on the final plan.  
[16:44] So, if I hit go ahead and approve and sign off, you'll see that it actually moves forward to fulfilling the side effects of this execution, so it's going to dispatch to the pharmacy,  
[16:53] and it's going to send the invite the send the invoice to the insurance company,  
[16:56] thus completing this agent loop.  
[17:01] Great, so to circle back to where we started,  
[17:03] the bottleneck for this agent was not intelligence. There's plenty of models out there smart enough today to draft discharge plans. It was trust.  
[17:10] And this is just one example, this agent.  
[17:13] Basically, the same foundational primitives of suspension,  
[17:17] suspension, durability,  
[17:19] and isolation can be used to take any high-stakes agent  
[17:23] and make it something you can trust with real-world data,  
[17:25] with real-world customers, and real-world consequences.  
[17:29] Thank you.
