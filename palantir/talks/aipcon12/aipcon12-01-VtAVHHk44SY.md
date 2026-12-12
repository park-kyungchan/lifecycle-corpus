---
event: aipcon12
index: 1
video_id: VtAVHHk44SY
title: "Why We Built Palantir Apollo: Resilient Software at Scale | In the Spotlight at AIPCon 12"
url: https://www.youtube.com/watch?v=VtAVHHk44SY
duration: 6:48
session_type: interview
speakers:
  - name: Unknown speaker 1
  - name: Unknown speaker 2
products: [Apollo, Ontology]
organizations: [Palantir]
summary: The speakers explain why Apollo was built to manage software across many heterogeneous environments. They discuss how faster development can move the bottleneck to delivery and operations, and how sovereignty increases the number and diversity of environments. The discussion frames resilience as the ability to continue delivering capabilities while handling failures and rollbacks.
keywords: [apollo, resilience, deployment, sovereignty, rollback, environments, continuous delivery, operations]
source: palantir/raw/talks/aipcon12/aipcon12-01-VtAVHHk44SY.md
corrections: 0
transcript_source: asr
writer_model: codex
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Why We Built Palantir Apollo: Resilient Software at Scale | In the Spotlight at AIPCon 12

## TL;DR
- Apollo was built for deployments spanning different hardware and environments.
- The speakers distinguish writing code from delivering and operating it, and describe the latter as a bottleneck.
- They connect resilient delivery to recovering from operational failures and keeping releases moving across sovereignty boundaries.

## Outline
1. [00:00-02:05] Why Apollo was built for distributed environments
2. [02:05-03:29] The bottleneck moves from writing code to operating it
3. [03:29-05:23] Resilience, downtime, and continuing delivery
4. [05:23-06:48] Sovereignty and heterogeneous deployments

## Transcript

### [00:00-02:05] Why Apollo was built for distributed environments

[00:10] So instead of us talking about what is Apollo, why did we create Apollo?

[00:14] So one of the things that has been true about Palantir since our founding is that we solved the hardest problems that organizations have.

[00:22] As we were getting going, those organizations we were working with, global law enforcement, global defense, had the problem not only of connecting their data they had,

[00:32] but to the information they knew about that data, the nouns and verbs as we often call it in ontology,

[00:37] the places they needed to do that all over the world, back of a Humvee, forward operating bases, secure environments, and distributed.

[00:45] And whenever you think about deploying SaaS software, a lot of times I can deploy to five very large multi-tenant environments and distribute to my hundreds of thousands of customers.

[00:54] For us it looked much more like thousands of environments, all of which on unique hardware and unique domains,

[01:00] and to manage both the complexity of the types of products we build and deliver via forward deployed engineering, custom and directly for individual customers, and to all those environments.

[01:10] The level of complexity multiplies and exponentially increases.

[01:14] So what Apollo does at its core is manages all of the environments, what needs to be true about them, the operating system that ensures secure runtimes,

[01:24] and does that at the scale we need, which is thousands and tens of thousands of times a day, essentially coming to the core thing I think we'll get into.

[01:32] Robots have to do that. It simply can't be humans, and that has been true for us even before we were using any sort of human agent assisted coding or things like that.

[01:41] But what we're seeing in the environment where there's a lot of systems going down in the news and everything else, I think people are worried that that is from an attack.

[01:48] And I think what we've seen and proven through that is actually that's because people are trying to get ahead of this and patch,

[01:53] and the landscape for actually deploying their software patches is actually causing the problem.

[01:58] Because traditionally in enterprise landscape it's like months and months to get a patch to production.

[02:03] But we can do this in hours and days now.

### [02:05-03:29] The bottleneck moves from writing code to operating it

[02:05] What we've seen is like this bottleneck frontier moving over time.

[02:10] I think the first thing was just in developing the software that accomplished the task.

[02:16] And with things like agentic assisted coding and more developers being able to use wider swaths of their own IT environment, development practices,

[02:26] a lot of organizations have been through a bit of that first bottleneck, just writing the code that should do what they expect it to do.

[02:34] Then the next bottleneck was securing that code.

[02:36] And that was a two factor where it was both there's more and more literally commits and lines of codes as agents support humans writing it,

[02:45] and adversaries are using more agents to find and go through this, you know, previously almost security through obscurity.

[02:53] The challenge of just how hard it is to exploit code has gone down.

[02:57] If you break up CI and CD, the CD side of that has way less focus, I think, from the deployment and specifically the operation.

[03:06] Because even when software is deployed, it doesn't stay static.

[03:10] In a good way, you should be shipping 10,000 times more than you ever were before.

[03:14] But are you delivering, are you implementing 10,000 times more?

[03:17] We see this like bottleneck moving.

[03:19] And at its core, Apollo doesn't view that as a spectrum, it views it a core piece of the operation,

[03:25] as the software is only built so that it can be deployed and implemented.

### [03:29-05:23] Resilience, downtime, and continuing delivery

[03:29] I really think the word probably, I said this on Twitter, of like the word of 2027 is really resilience.

[03:34] The security and the deployment come together of like I have to build a resilient environment, which is more than just patching.

[03:40] I think we would view security as evidence of good deployment, not as the reason you do good deployment.

[03:48] Yeah, I like that.

[03:49] Because kind of the whole point is, to your point of resilience, whether one of my systems goes down because I have to roll it back,

[03:56] because there's a vulnerability and I have certain compliance I need to meet.

[04:00] Whether it's because something was integrated incorrectly.

[04:03] Whether it's because some piece of logic on the back end was incorrectly configured and it's losing us money.

[04:09] Whatever the cause of the resilience, it still has the same organizational impact of downtime.

[04:14] And yes, downtime is driven at the moment and there are a lot of things in the security and remediation side.

[04:21] I would sort of view that as, you know, there's a lot of sludge in the pipe that is coming through.

[04:25] But even if I could tell you tomorrow I'm going to snap my fingers and you will start with zero vulnerabilities,

[04:31] step one, an hour from now that will no longer be true.

[04:34] But more importantly, there are gains of alpha in your organization that there is an opportunity cost to not be deploying new capabilities,

[04:44] new assets, new features, new expansiveness when it comes to the breadth of tools you're using.

[04:50] And so I view Apollo and the security points you're making on resilience all as interconnected,

[04:56] but resilience really should define the ability for software, whether your business is internal to software

[05:02] or whether software is an enabler, resilience should be the resilient capability to deliver new capable software continuously

[05:10] and security is a feature of that.

[05:12] Feature sets are a feature of that.

[05:14] And I think that's really a mental model is that should be something that is driving outcomes,

[05:19] not just a defensive posture as valuable as security is.

### [05:23-06:48] Sovereignty and heterogeneous deployments

[05:23] And I think another thing that feeds well into your point of resilience is, you know,

[05:30] sovereignty has been an incredibly big focus of ours recently and sovereignty usually comes with complexity.

[05:36] You know, all good things come with complexity and a piece of complexity that comes with sovereignty is many organizations are seeing the value of owning more of their own hardware,

[05:44] owning more of their weights and their inference and owning more of their boundary.

[05:49] Well, that all comes with more environments, more things you need to manage.

[05:54] The point of Apollo is I'm expecting my code to work.

[05:56] The question is, what should that code do?

[05:58] And that's a very different mental model when it comes to writing software versus a defensive posture of how could I get this software to run securely

[06:05] instead of I'm going to expect it to run securely in an environment where HA is an expected standard,

[06:11] blue-green deployments are the only way things go forward.

[06:14] We're always failing forward, building forward.

[06:17] That mental model shifts a lot of how you think about where you can gain insight,

[06:22] how you can take that insight and turn it into actionable software that drives the off of your business.

[06:29] And that's really at the heart of Apollo as an accelerator for this currently, I would call it the cognitive gap of knowing what I want to do and being able to do it.

## Key facts

| Fact | Value as stated | Time |
| --- | --- | --- |
| Deployment footprint motivating Apollo | Thousands of environments on distinct hardware and domains | 00:54 |
| Capabilities relevant to resilient delivery | High availability and blue-green deployment are cited as expectations | 06:05 |

## Corrections log

No lexical corrections applied. Speaker labels are omitted from the transcript because ASR did not identify speakers.
