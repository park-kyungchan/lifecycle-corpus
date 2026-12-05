---
event: devcon6
index: 1
video_id: sohHJ-RL7xc
title: Agents That Do Real Work | Hype Reel | DevCon 6
url: https://www.youtube.com/watch?v=sohHJ-RL7xc
duration: 4:08
session_type: hype-reel
speakers:
  - name: Unknown speaker 1
  - name: Unknown speaker 2
  - name: Unknown speaker 3
  - name: Unknown speaker 4
  - name: Unknown speaker 5
  - name: Unknown speaker 6
products: [Orchestrator, Agent Engine, Agent SDK, AIP Evolve, SuperRepo, Foundry, Ontology, Palantir]
organizations: []
summary: A hype reel for DevCon 6 that mixes Palantir presenter clips with customer and builder reactions. It introduces the Agent Stack, a set of products for production agents, and frames agent trust as the main bottleneck. Orchestrator is described as providing suspension, durability and isolation. Agent Engine and Agent SDK, AIP Evolve (stated to cut latency by 60 to 90%) and the SuperRepo developer experience are teased. A maritime example shows an Agent Engine agent rerouting ships after a human rejects an alert.
keywords: [agent stack, trust, orchestrator, durability, isolation, agent engine, agent sdk, aip evolve, superrepo, ontology, maritime, human-in-the-loop]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-01-sohHJ-RL7xc.md
corrections: 7
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Agents That Do Real Work | Hype Reel | DevCon 6

## TL;DR
- Palantir launches the Agent Stack, a set of products for building production agents.
- The stated bottleneck for agent usefulness is trust, not intelligence.
- Orchestrator uses the primitives of suspension, durability and isolation to make high-stakes agents trustworthy.
- Agent Engine is the API and runtime layer that hosts agent primitives; the Agent SDK is used to build agents on top of it.
- AIP Evolve deploys teams of agents to optimize AI systems against an objective; the reel states it cut latency by 60 to 90%.
- SuperRepo is the developer experience in which anything doable in the platform is defined in code.

## Outline
1. [00:06-01:23] Agent trust and Orchestrator
   1.1 [00:06-00:40] Why real-work agents need understanding and trust; Agent Stack launch
   1.2 [00:40-01:23] Trust as the bottleneck; Orchestrator primitives; customer reactions
2. [01:23-02:05] Agent Engine and Agent SDK
3. [02:05-02:50] AIP Evolve
4. [02:50-03:14] SuperRepo developer experience
5. [03:14-04:08] Maritime customer example and closing

## Transcript

### [00:06-01:23] Agent trust and Orchestrator
[00:06] **Speaker 1:** If you want to build agents that are doing real work, this means that we need to be able to understand their work and build trust before increasing their autonomy. Agents go through all of these complex series of interactions. Failures from model APIs or external systems can leave an agent process in an incomplete state. And this is doubly true with agents that can span not just minutes, but hours, days, or weeks. Today, we're launching the Agent Stack, a set of products to help you build production agents with the lessons that we've learned built-in.

[00:40] **Speaker 2:** The bottleneck for an agent's usefulness today is often not intelligence, it is trust. Making agents trustworthy enough to put into production is a problem we've been solving at Palantir for years now, and we've codified a lot of those learnings into our new product called Orchestrator. The same foundational primitives of suspension, durability, and isolation can be used to take any high-stakes agent and make it something you can trust with real-world data, with real-world customers, and real-world consequences.

[01:08] **Speaker 3:** We've got a handful of black box agents right now that just run behind the scenes. It's "trust, but verify." And the Orchestrator is just going to make things easier. Helios Network [?] or anything like that, the persistence of the [statement scenes [?]] is really important.

### [01:23-02:05] Agent Engine and Agent SDK
[01:23] **Speaker 4:** Agents aren't one shape. I'm going to talk about our new Agent Engine and our new Agent SDK. Agent Engine is the API and runtime layer that hosts and runs our agent primitives. And the Agent SDK helps you easily build agents that run on top. This will make it extremely easy for anyone in your organization to define complex agents.

[01:49] **Speaker 3:** The Orchestrator and Agent Engine is what I'm really excited about, and I think it's going to help us orchestrate between the humans and the AIs, and now we can do it in an interactive fashion, where a human can correct the AI. It's a much better workflow for us.

### [02:05-02:50] AIP Evolve
[02:05] **Speaker 4:** We often find ourselves asking, "Is the agent correct?" We want to know, is it performant? Is it being efficient? Is it using too much compute?

[02:13] **Speaker 4:** I'm extremely excited to launch AIP Evolve, which is our new product for agentic optimization. It can take any of your AI systems, and it will deploy teams of agents against those to optimize any objective that you have to make your AI systems better. Ultimately, what Evolve was able to deliver here: it was able to cut latency by 60 to 90%.

[02:32] **Speaker 5:** I actually got to try out letting AIP Evolve evaluate the accuracy of my text extraction, feeding AIP Evolve a complete session context with how the project started, what the business use case is, what the proposed flow is, and what you generated. Can we improve upon it?

### [02:50-03:14] SuperRepo developer experience
[02:50] **Speaker 4:** Now I want to talk about the experience that underlies all of this, which is the developer experience. That's what we call the SuperRepo. By condensing this entire stack, you'll be able to define future automations and agents, you'll be able to build pipelines. Anything that you can do in the platform should be defined through the SuperRepo.

[03:06] **Speaker 6:** The biggest tool that helped us get off the ground was SuperRepo. We were able to set up the whole stack, from the ontology layer up to the front end, the 14 [?] Foundry, super fast.

### [03:14-04:08] Maritime customer example and closing
[03:14] **Speaker 6:** We actually solved a problem in the maritime industry. Both our AI agents in here are built on the brand new Agent Engine stack. The military ship has a UI where they can go in and review the alerts. If for some reason they can't respond, they can hit "reject." The Agent Engine triggers that back and it automatically starts reprioritizing and rerouting ships. The last piece is the compounding ontology that we have. The two AI agent engines, you can see the table Q models [?]. The idea here for compounding ontology is to start expanding it to other views. So, it's one big human-to-agent loop.

[03:47] **Speaker 1:** It's an incredible honor to experience this evolution across the tech industry and to see how we build together on the platform into the future.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Product set launched | Agent Stack | 00:06 |
| New product for trust in agents | Orchestrator (suspension, durability, isolation) | 00:40 |
| Agent Engine | API and runtime layer hosting agent primitives | 01:23 |
| AIP Evolve latency result | cut latency by 60 to 90% | 02:13 |
| Developer experience | SuperRepo | 02:50 |
| Maritime example | Agent Engine reprioritizes and reroutes ships on rejected alerts | 03:14 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 01:08 | We got a handful | We've got a handful | high | grammar of ASR |
| 01:08 | Helios Network | Helios Network [?] | low | unclear name, kept raw |
| 01:08 | of the statement scenes | [statement scenes [?]] | low | unintelligible, kept raw |
| 01:23 | Agents aren't one shade | Agents aren't one shape | medium | likely mishearing of "shape" |
| 02:13 | agentic optimization / AIP Evolve | AIP Evolve | high | canonical product name |
| 03:06 | the 14 Foundry | the 14 [?] Foundry | low | unclear, kept raw |
| 03:14 | table Q models | table Q models [?] | low | unclear, kept raw |
