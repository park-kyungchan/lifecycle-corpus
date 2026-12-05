---
event: devcon7
index: 1
video_id: rlfYLQzzrcQ
title: "Beating the Frontier with Sovereign AI | DevCon 7"
url: https://www.youtube.com/watch?v=rlfYLQzzrcQ
duration: 4:29
session_type: hype-reel
speakers:
  - name: Shyam Sankar
  - name: Unknown speakers 2-21
    role: short clips from customers, Palantir staff and hackathon participants; the talk itself gives no names
products: [AIP, Orchestrator, Agent Builder, AIP Logic, AI FDE, Model Studio, Regional GPU Hubs, OSDK, Ontology, Gemma]
organizations: [Palantir, Claude]
summary: A DevCon 7 hype reel on sovereign AI, built from short clips. Speakers define sovereignty as ownership of the value an organization creates, argue that trust and operational benchmarks matter more than frontier-model scores, and show a tuned four billion parameter model reaching about 73% balanced accuracy with 20% as many false alerts. It announces Regional GPU Hubs for AIP and multi-adapter deployments, teases several upcoming features, and ends with hackathon participants describing how fine-tuning custom models and the new toolkit let them beat the frontier in 36 hours.
keywords: [sovereign ai, sovereignty, frontier models, fine-tuning, regional gpu hubs, multi-adapter deployments, agent builder, model studio, gemma, hackathon, evals, orchestrator]
source: palantir/raw/talks/devcon6-7/transcripts/devcon7-01-rlfYLQzzrcQ.md
corrections: 8
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Beating the Frontier with Sovereign AI | DevCon 7

## TL;DR
- Sovereignty is framed as ownership over the value an organization creates; if data, logic and decisions are locked into an external system, so is the advantage.
- Trust, not intelligence, is described as the biggest bottleneck for agents; Orchestrator provides durable infrastructure so failed calls do not abandon tasks.
- A tuned four billion parameter model reached about 73% balanced accuracy at a fraction of the cost and produced only 20% as many false alerts.
- Regional GPU Hubs for AIP and multi-adapter deployments (hundreds of adapters without hundreds of GPUs) are launched.
- A hackathon team fine-tuned its own custom Gemma 4 with Model Studio and matched performance for far less money and better latency.
- The hackathon ran 36 hours; Agent Builder was the biggest token consumer this time, replacing AIDE.

## Outline
1. [00:09-00:41] Sovereignty defined
2. [00:41-01:34] Trust and persistent agent sessions
3. [01:34-02:14] Owning the benchmark and the model layer
4. [02:14-02:32] Launch: Regional GPU Hubs and multi-adapter deployments
5. [02:32-03:04] Feature teasers
6. [03:04-04:22] Hackathon voices
   6.1 [03:04-03:33] Custom models and ownership
   6.2 [03:33-04:22] Toolkit and taking control

## Transcript

### [00:09-00:41] Sovereignty defined

[00:09] **Shyam Sankar:** Retaining and amplifying an organization's sovereignty, we think of as an active modality, not just a passive preference. It requires, we believe, a modular architecture that is designed from the ground up to represent and harness your organization's particular knowledge as it exists today, and as you build it into the future.

[00:27] **Speaker 2:** Sovereignty means ownership over the value that your organization creates. It's alpha. If the data, logic, and decisions that power that alpha are locked into an external system, then so is your advantage.

### [00:41-01:34] Trust and persistent agent sessions

[00:41] **Speaker 3:** Trust is often the biggest bottleneck, not intelligence. Trust comes from being able to verify the agents' work. Our rebooking agent runs in sessions that last forever. Orchestrator provides durable infrastructure that lets our agent recover from failures, so a failed call doesn't mean an abandoned task. The Agent SDK gives us the flexibility to build different kinds of agents.

[01:03] **Speaker 4:** The best feature that I saw at the agent editor level is being able to add coded and restrictive ways of not having to rely so much on prompt beam [?], but being able to intricately say, agent, you have to do this first. You have to look through this documentation first before you even proceed with the action.

[01:23] **Speaker 5:** With those persistent sessions, I can have it constantly running in the background, responding to real world events as they're happening, not waiting on me. Certain things can just be taking place in an automated state, with high degrees of confidence.

### [01:34-02:14] Owning the benchmark and the model layer

[01:34] **Speaker 6:** Nobody running an airline is thinking about the score on the eval for Humanity's Last Exam. They're thinking about how many passengers arrived on time and how fast the stranded ones got home. None of these benchmarks can tell you which model is going to get your passengers home.

[01:50] **Speaker 7:** We own the benchmark, we shaped the model with our operational data, and then we control how it improves. And this is sovereignty extended to the model layer.

[02:00] **Speaker 8:** After tuning a small four billion parameter model, it reached about a 73% balanced accuracy at a fraction of the cost. It also produced only 20% as many false alerts. Generic Frontier models could be beaten by using our unique construction Alpha.

### [02:14-02:32] Launch: Regional GPU Hubs and multi-adapter deployments

[02:14] **Speaker 9:** Today, we're launching something called Regional GPU Hubs for AIP. AIP will fetch the GPUs from the regional GPU pool, and it will launch your model to give you reliable and scalable inference for production workloads. We're also adding something that we call multi-adapter deployments, which means you can deploy hundreds of adapters without requiring hundreds of GPUs for inference.

### [02:32-03:04] Feature teasers

[02:32] **Speaker 10:** We also want to give you an exclusive view on the features that you've all been asking for.

[02:37] **Speaker 11:** Streaming has been an enigma for way too long. Over the past couple of quarters, our team has rolled up our sleeves and gotten to work.

[02:43] **Speaker 12:** And I'm excited to share how we've made branching even more global.

[02:46] **Speaker 13:** I'm a dev on Pilot. Pilot now supports building in any existing OSDK app or widgets.

[02:51] **Speaker 14:** Turn this visual finding into structured Ontology data in just a few clicks.

[02:56] **Speaker 15:** We'll have an experimental preview of headless AIDE, so you can have your session continue running, even when you're away from your laptop. Very excited for you to try it out. Thank you.

### [03:04-04:22] Hackathon voices

[03:04] **Speaker 16:** AIDE has been the biggest consumer of tokens at every hackathon. No surprise. But this hackathon, that award goes to Agent Builder.

[03:13] **Speaker 17:** The Model Studio capability, we fine-tuned our own custom Gemma 4. We showed we can match performance for way less money and better latency.

[03:24] **Speaker 18:** What does saving time on a report get you?

[03:27] **Speaker 19:** Saving lives. Hey, if Claude goes down, then what do we do? But if we own the models, we own everything that we're doing, we can know it's going to be there for us.

[03:33] **Shyam Sankar:** The spirit of DevCon is to build, to equip you to be able to control your destiny.

[03:38] **Speaker 16:** 36 hours to move the needle, beat the frontier, building incredible, incredible sovereign AI workflows.

[03:45] **Speaker 20:** Could you maybe highlight again, once more, how the new toolkit that you've learned in the last two days actually made a difference for you?

[03:52] **Speaker 19:** It's all of it. We worked with Agent Builder, we did AIP Logic, AI FDE came in clutch, the Evaluation Studio, all that helped us to generate models, helped us fine-tune, helped us evaluate.

[04:03] **Speaker 21:** Before, we were kind of dependent on where the Frontier moved, and now we have this entire new dimension to how we can tune our workflows and take ownership, take control all of it with just maximum ease.

[04:18] **Speaker 16:** It's such a pleasure to get to watch what you build, how you use our platform, and what you take away from DevCon.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Tuned model size | four billion parameters | 02:00 |
| Balanced accuracy after tuning | about 73% | 02:00 |
| False alerts relative to baseline | only 20% as many | 02:00 |
| Launch | Regional GPU Hubs for AIP | 02:14 |
| Launch | Multi-adapter deployments: hundreds of adapters without hundreds of GPUs | 02:14 |
| Feature preview | Experimental headless AIDE (sessions keep running while away from laptop) | 02:56 |
| Pilot update | Pilot supports building in any existing OSDK app or widgets | 02:46 |
| Hackathon length | 36 hours | 03:38 |
| Biggest token consumer at this hackathon | Agent Builder (previously AIDE) | 03:04 |
| Custom model fine-tuned | Gemma 4 via Model Studio | 03:13 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 01:03 | prompt beam | prompt beam [?] | low | Probably "prompt bloat" or "prompt engineering", not certain |
| 01:34 | humanities last exam | Humanity's Last Exam | high | Known benchmark name |
| 02:14 | regional GPU hubs | Regional GPU Hubs | high | Canonical product name |
| 03:52 | AIFDE | AI FDE | high | Canonical name per style guide |
| 03:52 | the Evaluation Studio | the Evaluation Studio | low | Possibly AIP Evals; kept as spoken |
| 02:56 | AIDE | AIDE | low | Product name kept as spoken; spelling not verified elsewhere |
| 02:46 | Pilot | Pilot | low | Product name kept as spoken; not in the canonical list |
| 03:09 | ... that award goes to Agent Builder | unchanged | medium | Capitalized as product name |
