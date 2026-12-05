---
event: devcon6
index: 10
video_id: IDZVaKc6MGQ
title: "Code in Prod: Apollo x NVIDIA for Sovereign AI"
url: https://www.youtube.com/watch?v=IDZVaKc6MGQ
duration: 14:40
session_type: code-in-prod
speakers:
  - name: Vasil
    role: Forward-deployed engineer, Palantir
  - name: Tim
    role: Leads Public Sector Field Engineering, NVIDIA
products: [Apollo, AIP, AIP Logic, Foundry, Ontology, Nemotron, NVIDIA NIM]
organizations: [NVIDIA]
summary: Vasil of Palantir and Tim of NVIDIA present a joint approach to sovereign AI that avoids a trade-off between owning the stack and frontier capability. Tim covers the Nemotron 3 family, including the 550 billion parameter Nemotron 3 Ultra, and NVIDIA NIM microservices. Vasil explains Apollo as the operating system for software delivery with a hub-and-spoke architecture and no ingress to spokes. A demo imports the Nemotron-3-Ultra NIM into an Apollo hub through a Release Importer, deploys the AIP proxy, registers the model in AIP, and uses it in AIP Logic.
keywords: [sovereign ai, apollo, nvidia, nemotron, nim, aip, hub-and-spoke, air-gapped, open models, model weights, release importer, aip proxy]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-10-IDZVaKc6MGQ.md
corrections: 9
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Code in Prod: Apollo x NVIDIA for Sovereign AI

## TL;DR
- The speakers frame sovereign AI as owning your models, weights and infrastructure while keeping them current, secure and deployed to every environment.
- NVIDIA supplies open, hardware-tuned models; Apollo distributes and maintains them; AIP turns them into operational value without data leaving customer control.
- Nemotron 3 Ultra has 550 billion parameters and is stated to generate tokens five times faster than leading alternative open models.
- Deploying enterprise-grade models typically requires 3 to 6 weeks of manual engineering, which NVIDIA NIM automates.
- Apollo is hub-and-spoke: spokes need no ingress and only reach out to the hub.
- The demo imports Nemotron-3-Ultra into Apollo, deploys the AIP proxy, registers it in AIP with inherited access controls and token budgets, and runs it in AIP Logic.

## Outline
1. [00:00-03:13] Sovereign AI challenge
2. [03:13-08:31] NVIDIA Nemotron models and NIM (Tim)
   2.1 [03:55-05:48] Nemotron 3 family and Ultra
   2.2 [05:48-07:48] NVIDIA NIM
   2.3 [08:07-08:31] Publishing NIMs to Apollo hub
3. [08:48-11:02] Apollo overview
4. [11:02-12:12] AIP and the Ontology
5. [12:17-14:36] Demo: shipping Nemotron-3-Ultra via Apollo into AIP
6. [14:36-14:40] Closing

## Transcript
### [00:00-03:13] Sovereign AI challenge

[00:00] **Vasil:** Hi everyone. My name is Vasil and I'm a forward-deployed engineer here at Palantir. I have Tim with me who leads Public Sector Field Engineering at NVIDIA. We recently partnered and in this session we're going to share what we built together and, more importantly, why we built it. So, we're going to start with the "why": the sovereign AI challenge. Then Tim's going to take us through the NVIDIA Nemotron models and what a NIM actually is. I'm going to come back for an Apollo and AIP overview and then we're going to show you how the thing works in action by shipping a NIM through Apollo and using it in AIP. Finally, we'll have some time for Q&A at the end.

[00:49] **Vasil:** So, let me start with the claim: your AI sovereignty dictates your institution's future. Sovereignty is the precondition for choice. Relinquish it and you've handed your future choices to someone else. Nowhere is that more apparent than your weights. Your institution's distilled, hard-won knowledge. Control them and you control your fate. Lose them, and your alpha migrates into someone else's business. This isn't theoretical. The institutions doing the high-stakes work: on the battlefield, in the hospital, on the factory floor, these are the ones least willing to hand their data over to someone else. So, institutions feel forced to pick a side. Rent the frontier: capability arrives fast, but you never own your weights. Or own the stack. You keep control, but then you inherit a second job: maintenance, patching, vulnerabilities, hardware tuning, distribution, and then sometimes the model doesn't even reach a real business problem.

[02:04] **Vasil:** So that trade-off is false. There's no contradiction between sovereignty and capability. You just need the right architecture. And it comes down to two problems. First, you have to own your AI: your models, your weights, the infrastructure they run on. And second, you have to make it deliver. AI has to stay up-to-date, secure, and reach every environment you run: from 100 factories to an air-gapped network or the edge. And then go straight to work on your problems. NVIDIA solves the first problem by shipping world-class open models tuned to the hardware and readily available to be deployed everywhere. Palantir solves the second via Apollo, which distributes and maintains those models across your whole footprint. Then AIP turns them into safe, precise, operational value without your data ever leaving your control. So, sovereign and frontier-capable is no longer a trade-off. That's what we built and I'm going to hand it over to Tim to talk about the models.

### [03:13-08:31] NVIDIA Nemotron models and NIM

[03:13] **Tim:** Thank you, Vasil. So hi everyone. The future of AI intelligence needs an open, collaborative ecosystem. At NVIDIA, we are leading that charge by providing open models to empower our partners to integrate, to customize and innovate against. From physical AI to agentic AI, we're rapidly expanding our open-source repositories to fuel global innovation across every major industry. We aren't just building the world's best hardware. We're driving open-source software stacks that bring it to life.

[03:55] **Tim:** Central to our open models is our Nemotron model family, engineered specifically to deliver efficient, intelligent reasoning across a variety of compute footprints. Spanning from nimble configurations like Nano to enterprise-scale architectures, this model family democratizes top-tier cognitive capabilities. It represents our commitment to providing models that are open, accessible, and ready to tackle unique workloads.

[04:31] **Tim:** At the top of the Nemotron 3 lineup is our Nemotron 3 Ultra model, our flagship model. With 550 billion parameters, it's purpose-built for frontier-level reasoning, complex orchestration, and multi-turn agent workflows. Ideal for enterprises moving beyond basic queries into autonomous, agentic AI systems. Three breakthroughs make Ultra stand out: it learns from multiple expert teachers, runs from a single checkpoint across Hopper and Blackwell, and is trained for real agent workflows, giving developers higher intelligence, simpler deployment, and more dependable automation. Ultra routinely punches above its weight class in instruction-following, coding, and long-horizon planning. By optimizing token efficiency, it reduces cost per task while maintaining high accuracy. And one of the most exciting things about Ultra is that it delivers frontier-level intelligence while generating tokens five times faster than leading alternative open models.

[05:48] **Tim:** As partners seek to adopt and deploy open models, though, often the first question that we get asked is how to set up an inference stack, and then how to ensure that it's optimized. A do-it-yourself approach works great for early prototyping, but it quickly results in operational sprawl. To enable partners to quickly deploy GPU-optimized inference stacks, we recognized a critical need to provide partners with basically an LLM inference stack in a box, optimized from the ground up to run efficiently on their specific GPU cluster configuration. That foundational need is exactly why we built NVIDIA NIM. NIM handles the complexity of deploying and operating models so that your team doesn't have to. NIM combines managed API simplicity with self-hosted control. NIM microservices package everything needed: the latest models, optimized inference runtimes, standard inference and observability APIs, delivered as enterprise-grade containers that run anywhere: on a workstation, in your on-prem data center, or even in the cloud. By using a NIM, partners can spin up production-ready model endpoints in minutes with built-in observability, the ability to auto-scale, and updates. Deploying enterprise-grade AI models typically requires 3 to 6 weeks of manual engineering, performance optimization, security hardening, and infrastructure setup. NVIDIA NIM completely changes that by automating the entire lifecycle out of the box, letting your team get to an optimized model endpoint up and running faster.

[07:48] *[Source gap: text between 07:48 ("NIM optimizes...") and 07:54 is incomplete in the source.]*

[07:54] **Tim:** The next challenge though, is effectively managing upgrades and deployments across clusters as enterprises scale multiple LLMs across various nodes, and even to the edge, and how to deal with dozens or even hundreds of deployments effectively. By publishing your NVIDIA NIM to Palantir Apollo hub, partners can auto-deploy and upgrade LLMs across their environments through Palantir's hub-and-spoke architecture, combining the GPU optimization of a NIM with Apollo's seamless deployment management. I'll go ahead and turn it over to Vasil to go into a bit more detail on what Apollo is, and then we'll demo the integration we built of deploying Nemotron-3-Ultra NIM through Apollo. Thank you.

### [08:48-11:02] Apollo overview

[08:48] **Vasil:** Thanks, Tim. So, Tim just showed how a NIM turns weeks of model development and tuning into hours on one cluster. But you don't run one cluster. You're on hundreds of clusters, no two alike: cloud, on-prem, the edge. And all of them are changing. Doing it once is a demo. Doing it everywhere is the second problem we outlined in the beginning of this presentation. That's Apollo, the operating system for software delivery. Apollo lets you declare what you need to run, where, and with what versions, then it makes it true, then it keeps it true continuously across every environment, upgrading, patching, monitoring on its own, and minimizing downtime. The result is sovereign infrastructure without the operational tax.

[09:47] **Vasil:** Can we go back? Okay. So, everything I just described, Palantir runs on it. Our own software ships through Apollo. Apollo ships through Apollo as well. The order of upgrades we do in a week is hundreds of thousands, automatically. When a vulnerability gets discovered, the affected versions get pulled from production. Apollo does it on its own. No need for a manual sweep, no need for a war room. And then new releases earn their way to production through promotion pipelines. They start on canary, and then they make their way downstream based on risk and compliance requirements. One piece of architecture worth mentioning is that Apollo is hub-and-spoke. So, the spokes are the environments where your software runs, and there's no ingress required to those spokes. They only reach out to the hub. This enables us and our partners to ship software to environments where other solutions can't really reach.

### [11:02-12:12] AIP and the Ontology

[11:02] **Vasil:** So, Apollo gets Nemotron running and keeps it current. But even a frontier model is just a raw capability. It's intelligence without context, and it becomes valuable only when you connect it to your operations: your data, your logic, your ability to act. That connective tissue is the Ontology, Palantir's shared world for human and AI teams. It's where the model stops answering questions in a chat interface and starts doing work: driving agents, triggering actions, writing back to the systems that run your business. Under one governance model and without [source cut]

[11:43] **Vasil:** And plugging Nemotron in via Apollo is just another deployment. It arrives to Apollo, registers in AIP as a governed model. It's instantly available to every workflow that's already built on your Ontology. That capability becomes a differentiating pillar for your business. The expertise you encode compounds as your alpha in your Ontology. Over to Tim to start the demo.

### [12:17-14:36] Demo: shipping Nemotron-3-Ultra via Apollo into AIP

[12:17] **Tim:** So, we're going to start here on the NGC Catalog and go down to the NVIDIA NIMs. And basically what this will do is bring up the page with all of our NVIDIA NIMs. I'm going to go ahead and go over to Nemotron-3-Ultra.

[12:30] **Tim:** And then we'll go ahead and showcase how to push this over. And so, this is the Release Importer we built as part of this demo. We can basically push the entire container image over to Apollo for scanning, or we can just reference the container image on NGC. We can also ship as a module or as an individual product. I'm just going to list all the default config that we're going to send over as part of this product into Apollo.

[12:56] **Tim:** And I'll scroll down here and show the Helm values, and then go ahead and hit start pushing this container image over into Apollo. And so, what we did there is basically ship just the container image, and I'm going to be pulling the weights directly from NGC on the individual spoke that Apollo will push Nemotron-3-Ultra to once it goes through the release pipeline. So, I'm going to head to open an Apollo hub.

[13:22] **Tim:** I'll switch tabs here. And as you can see, there we have Nemotron-3-Ultra.

[13:33] **Vasil:** And now, as we can tell, Nemotron-3-Ultra is already running in this environment. By the way, this environment is locked down, egress only, which means that we can't really hit Nemotron from the outside. To put it to work, we just need to deploy the AIP proxy. That's a standard Apollo module. A few clicks here in the UI or one command from the Apollo CLI, and then Nemotron-3-Ultra shows in Foundry and it's registered in AIP. By registering it in AIP, it inherits the same access controls as a first-class citizen in AIP, token budgets and so on. And then here in AIP Logic, which is Foundry's point-and-click agent builder, we can take it for a spin. It's ready immediately. A sovereign, NVIDIA-powered model ready to create and capture alpha.

[14:20] **Vasil:** So, what we're demonstrating here is a principle on one model, one environment, one workflow, but Apollo actually scales this to every model kept current across every environment you run, powering thousands of agents against your real operations.

### [14:36-14:40] Closing

[14:36] **Vasil:** Thank you, and we can open it now for questions.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Nemotron 3 Ultra size | 550 billion parameters | 04:31 |
| Ultra token generation speed | Five times faster than leading alternative open models | 05:35 |
| Typical manual model deployment effort | 3 to 6 weeks | 07:19 |
| NIM endpoint spin-up | Production-ready model endpoints in minutes | 07:05 |
| Ultra hardware | Single checkpoint across Hopper and Blackwell | 04:57 |
| Apollo upgrade volume | Order of hundreds of thousands of upgrades per week, automatically | 10:04 |
| Apollo architecture | Hub-and-spoke; no ingress required to spokes | 10:38 |
| Demo model | Nemotron-3-Ultra NIM via Apollo Release Importer; AIP proxy module; registered in AIP; used in AIP Logic | 12:17 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:04 | Vasil / Vassil | Vasil | medium | Spelling varies in source; the self-introduction gives Vasil |
| 08:31 | Vassil | Vasil | medium | Same speaker spelled inconsistently |
| 11:43 | Speaker 1 | Vasil | high | Speaker unified; continuation of Vasil |
| 09:47 | Speaker 1 | Vasil | high | Speaker unified |
| 02:48 | Part Palantir solves | Palantir solves | high | Stutter |
| 07:19 | Deploying integrate Deploying | Deploying | high | False start |
| 09:38 | task—uh, tax | tax | high | Disfluency; "operational tax" intended |
| 10:04 | The order of upgrades we do in a week is hundreds of thousands | The order of upgrades we do in a week is hundreds of thousands | low | Phrase kept as spoken; "the order of hundreds of thousands" likely intended |
| 12:03 | differentiation pillar differentiating pillar | differentiating pillar | high | Self-repair |
