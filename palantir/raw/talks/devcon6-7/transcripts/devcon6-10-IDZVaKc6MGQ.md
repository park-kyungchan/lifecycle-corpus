# Code in Prod: Apollo x NVIDIA for Sovereign AI | DevCon 6

- **Event**: `devcon6` (#10)
- **URL**: https://www.youtube.com/watch?v=IDZVaKc6MGQ
- **Duration**: `14:40` (`880`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=4`, `input_tokens=83138`, `output_tokens=4484`)

---

[00:00] Hi everyone. [00:02] My name is Vasil [00:04] um and I'm a forward-deployed engineer here at Palantir. [00:06] I have Tim with me who leads uh Public Sector Field Engineering at NVIDIA. [00:10] We recently partnered and in this session we're [00:13] going to share what we built together and, more importantly, why we build it. [00:19] So, we're going to start [00:20] with the "why": [00:22] the sovereign AI challenge. [00:24] Then Tim's going to take us through the NVIDIA Nemotron models [00:27] and what a NIM actually is. [00:30] Um [00:32] I'm going to come back for an Apollo and AIP overview [00:34] and then we're going to [00:36] show you how the thing works in action [00:38] uh by shipping a NIM through Apollo uh and using it in AIP. [00:43] Finally, we'll have some time for Q&A at the end. [00:49] So, let me start with the claim: [00:51] your AI sovereignty [00:54] dictates your institution's future. [00:55] Sovereignty is the precondition for choice. [00:58] Relinquish it [01:00] and you've handed your future choices to someone else. [01:03] No one- Nowhere is that more apparent than your weights. [01:06] Your institution's distilled, hard-won knowledge. [01:10] Control them [01:11] and you control your fate. [01:13] Lose them, and your alpha migrates into someone else's business. [01:16] This isn't theoretical. [01:18] The institutions doing the high-stakes work: on the battlefield, [01:21] in the hospital, on the factory floor, [01:24] these are the ones least willing to hand their data [01:28] over to someone else. [01:29] So, institutions feel forced [01:31] to pick a to pick a side. [01:34] Rent the frontier: [01:36] so, capability arrives fast, [01:38] but you never own your weights. [01:41] Or [01:42] own the stack. [01:44] You keep control, but then you inherit a second job: [01:46] maintenance, [01:48] patching, [01:49] vulnerabilities, hardware tuning, [01:52] distribution, and then [01:54] um [01:56] sometimes you- that the model doesn't even reach a real business problem. [02:04] So that trade-off is false. [02:06] There's no contradiction between sovereignty and capability. [02:11] You just need the right architecture. [02:13] And it comes down to two problems. [02:15] First, you have to own your AI: your models, your weights, [02:20] the infrastructure they run on. [02:22] And second, you have to make it deliver. [02:24] AI has to stay up-to-date, secure, and reach every environment you run: from 100 factories to an air-gapped network [02:32] or the edge. And then go straight to work [02:34] on your problems. [02:36] NVIDIA solves the first problem by [02:38] shipping [02:40] world-class [02:42] open models [02:43] tuned to the hardware [02:45] and [02:46] readily available to be deployed everywhere. [02:48] Part Palantir solves the second via Apollo which distributes and maintains those models across your whole footprint. [02:55] Then AIP turns them into safe, precise, operational value without your data ever leaving your control. [03:03] So, [03:04] sovereign and frontier-capable is no longer a trade-off. That's what we built and I'm going to hand it over to Tim uh to talk about the models. [03:13] Thank you, Vasil. [03:16] So hi everyone. The future of AI intelligence needs an open, collaborative ecosystem. [03:24] At NVIDIA, we are leading that charge [03:27] by providing open models [03:29] to empower our partners [03:32] to integrate, [03:34] to customize and innovate against. [03:36] From physical AI to agentic AI, [03:39] we're rapidly expanding our open-source repositories to fuel global innovation [03:44] across every major industry. [03:47] We aren't just building the world's best hardware. We're driving open-source software stacks [03:52] that bring it to life. [03:55] Central to our open models is our Nemotron model family. [03:59] In
[03:50] driving the open-source software stacks that bring it to life.

[03:55] Central to our open models is our Nemotron model family,

[04:00] engineered specifically to deliver efficient, intelligent reasoning across a variety of compute footprints.

[04:09] Spanning from nimble configurations like Nano to enterprise-scale architectures,

[04:15] this model family democratizes top-tier cognitive capabilities.

[04:20] It represents our commitment to providing models that are open,

[04:25] accessible, and ready to tackle unique workloads.

[04:31] At the top of the Nemotron 3 lineup is our Nemotron 3 Ultra model, our flagship model. With 550 billion parameters,

[04:40] it's purpose-built for frontier-level reasoning, complex orchestration,

[04:45] and multi-turn agent workflows.

[04:48] Ideal for enterprises moving beyond basic queries

[04:52] into autonomous, agentic AI systems.

[04:57] Three breakthroughs that make Ultra stand out:

[04:59] It learns from multiple expert teachers,

[05:03] runs from a single checkpoint across Hopper and Blackwell, and is trained for real agent workflows,

[05:10] giving developers higher intelligence,

[05:13] simpler deployment,

[05:14] and more dependable automation.

[05:18] Ultra routinely punches above its weight class in instruction-following,

[05:24] coding, and long-horizon planning.

[05:27] By optimizing token efficiency,

[05:30] it reduces cost per task while maintaining high accuracy.

[05:35] And one of the most exciting things about Ultra is that it delivers frontier-level intelligence

[05:41] while generating tokens five times faster than leading alternative open models.

[05:48] As partners seek to adopt and deploy open models, though, often the first question that we get asked is how to set up an inference stack, and then how to ensure that it's optimized.

[05:59] A do-it-yourself approach works great for early prototyping,

[06:03] but it quickly results in operational sprawl.

[06:07] To enable partners to quickly deploy GPU-optimized inference stacks,

[06:13] we recognized a critical need to provide partners with basically an LLM inference stack in a box,

[06:20] optimized from the ground up to run efficiently on their specific GPU cluster configuration.

[06:29] That foundational need is exactly why we built NVIDIA NIM.

[06:34] NIM handles the complexity of deploying and operating models so that your team doesn't have to.

[06:40] NIM combines managed API simplicity with self-hosted control.

[06:46] NIM Microservices package everything needed:

[06:49] the latest models, optimized inference runtimes, standard inference and observability APIs,

[06:55] delivered as enterprise-grade containers that run anywhere:

[07:00] on a workstation, in your on-prem data center, or even in the cloud.

[07:05] By using a NIM, partners can spin up production-ready model endpoints in minutes

[07:13] with built-in observability, the ability to auto-scale, and updates.

[07:19] Deploying integrate Deploying enterprise-grade AI models typically requires 3 to 6 weeks of manual engineering,

[07:27] performance optimization, security hardening, and infrastructure setup.

[07:34] NVIDIA NIM completely changes that by automating the entire lifecycle out of the box,

[07:40] letting your team get to an optimized model endpoint

[07:44] up and running faster.

[07:48] NIM optimizes
[07:54] The next challenge though, is effectively managing upgrades and deployments across clusters as enterprises scale multiple LLMs across various nodes, and even to the edge,  
[08:07] and how to deal with dozens or even hundreds of deployments effectively.  
[08:12] By publishing your NVIDIA NIM to Palantir Apollo hub,  
[08:17] partners can auto-deploy and upgrade LLMs across their environments through Palantir's hub-and-spoke architecture,  
[08:24] combining the GPU optimization of a NIM with Apollo's seamless deployment management.  
[08:31] I'll go ahead and turn it over to Vassil  
[08:33] to go into a bit more detail on what Apollo is,  
[08:36] and then we'll demo the integration we built of deploying Nemotron-3-Ultra NIM through Apollo.  
[08:44] Thank you.  
[08:48] **Vassil**: Thanks, Tim.  
[08:49] So, Tim just showed how a NIM turns weeks of model development and tuning  
[08:56] into hours  
[08:58] on one cluster.  
[08:59] But you don't run one cluster.  
[09:01] You're on hundreds of clusters,  
[09:03] no two alike: cloud, on-prem,  
[09:06] the edge.  
[09:08] And all of them are changing.  
[09:09] Doing it once is a demo.  
[09:12] Doing it everywhere is the second problem we outlined in the beginning of this presentation.  
[09:17] That's Apollo, the operating system for software delivery.  
[09:21] Apollo lets you declare what you need to run, where,  
[09:26] and with versions, then it makes it true,  
[09:28] then it keeps it true continuously across every environment, upgrading,  
[09:33] patching,  
[09:34] monitoring on its own, and while minimizing downtime.  
[09:38] The result is sovereign infrastructure without the operational task—uh, tax.  
[09:47] Can we go back?  
[09:53] Okay.  
[09:55] So, everything I just described,  
[09:57] Palantir runs on it.  
[09:59] Our own software ships through Apollo.  
[10:02] Apollo ships through Apollo as well.  
[10:04] Um the order of upgrades we do in a week  
[10:07] is hundreds of thousands  
[10:10] automatically.  
[10:12] When a vulnerability gets discovered,  
[10:14] the affected versions  
[10:16] get pulled from production.  
[10:18] Apollo does it on its own.  
[10:19] No need for a manual sweep, no need for a war room.  
[10:24] And then new releases earn their way  
[10:28] to production through promotion pipelines.  
[10:30] They start on canary, and then they're make they way their way downstream based on risk  
[10:35] and compliance requirements.  
[10:38] One piece of architecture worth mentioning is that Apollo is hub-and-spoke.  
[10:41] So, the spokes are the environments where your software runs,  
[10:46] and there's no ingress required to those spokes.  
[10:49] So,  
[10:50] they only reach out to the hub.  
[10:52] This enables us and our partners to ship software to environments where other solutions  
[10:58] can't really reach.  
[11:02] So,  
[11:04] Apollo gets Nemotron running  
[11:06] and keeps it current.  
[11:07] But even a frontier model is just a raw capability.  
[11:11] It's intelligence without context,  
[11:15] and it becomes valuable only when you connect it  
[11:18] to your operations: your data, your logic, your ability to act.  
[11:22] That connective tissue is the ontology, Palantir's shared world for human and AI teams.  
[11:27] It's where model stops answering questions in a chat interface and starts doing work:  
[11:32] driving agents, triggering actions,  
[11:35] writing back to the systems that run your business.  
[11:38] Under one governance model and without
[11:43] **Speaker 1:** And plugging Nemotron in  
[11:46] **Speaker 1:** via Apollo is just another deployment.  
[11:49] **Speaker 1:** It arrives to Apollo, registers in AIP as a, as a governed model. It's instantly available to every workflow that's already built on your Ontology.  
[11:59] **Speaker 1:** That capability becomes a differentiation pillar differentiating pillar for your business.  
[12:03] **Speaker 1:** The expertise expertise you encode compounds as your alpha in your Ontology.  
[12:12] **Speaker 1:** Over to Tim  
[12:13] **Speaker 1:** to do the demo, to start the demo.  
[12:17] **Tim:** So, we're going to start here on the NGC Catalog and go down to the NVIDIA NIMs. And basically what this will do is bring up the page with all of our NVIDIA NIMs. I'm going to go ahead and go over to Nemotron-3-Ultra.  
[12:30] **Tim:** And then we'll go ahead and showcase how to push this over. And so, this is the uh Release Importer we built as part of this demo. We can basically push the entire container image over to Apollo for scanning, or we can just reference uh the container image on NGC. We can also ship as a module or as an individual product. I'm just going to list all the default config that we're going to send over as part of this product into Apollo.  
[12:56] **Tim:** And I'll scroll down here and show the Helm values, and then go ahead and hit start pushing this uh container image over into Apollo. And so, what we did there is basically ship just the container image, and I'm going to be pulling the weights directly from NGC on the individual spoke that Apollo will push uh Nemotron-3-Ultra to once it goes through the release pipeline. So, I'm going to head uh to open an Apollo hub.  
[13:22] **Tim:** I'll switch tabs here. And as you can see, there we have Nemotron-3-Ultra.  
[13:33] **Speaker 1:** And now, as we can tell, Nemotron-3-Ultra is already running in this environment. By the way, this environment is locked down, egress only,  
[13:40] **Speaker 1:** which means that we can't really hit Nemotron from the outside.  
[13:45] **Speaker 1:** To put it to work, we just need to deploy the AIP proxy. That's a standard Apollo module. A few clicks here in the UI or one command from the Apollo CLI, and then Nemotron-3-Ultra shows in Foundry and it's registered in AIP.  
[13:58] **Speaker 1:** Um, it's actually  
[14:00] **Speaker 1:** by registering it in AIP, it inherits the same access controls as the first class citizen in AIP, token budgets and so on.  
[14:07] **Speaker 1:** And then here in AIP Logic, which is Foundry's uh point-and-click agent builder,  
[14:12] **Speaker 1:** we can um take it for its for a spin. It's ready immediately. A sovereign, NVIDIA-powered model ready to create and capture alpha.  
[14:20] **Speaker 1:** So, what we're demonstrating here is  
[14:24] **Speaker 1:** a principle on one model, one environment, one workflow, but Apollo actually scales this to every model kept current across  
[14:31] **Speaker 1:** every environment you run, powering thousands of agents against your real operations.  
[14:36] **Speaker 1:** Um, thank you, and we can open it now for questions.
