---
event: aipcon12
index: 2
video_id: VtAVHHk44SY
title: "Why We Built Palantir Apollo: Resilient Software at Scale | In the Spotlight at AIPCon 12"
url: https://www.youtube.com/watch?v=VtAVHHk44SY
duration: 06:49
session_type: interview
speakers:
  - name: "Chad Wahlquist"
    role: "Architect, Palantir"
  - name: "Zac Dannelly"
    role: "Deployment Strategist, Palantir"
products: [Apollo]
organizations: [Palantir]
summary: "Chad Wahlquist and Zac Dannelly explain why Palantir created Apollo to continuously deliver and operate resilient software across heterogeneous, multi-environment deployments."
keywords: [apollo, resilient software, continuous delivery, multi-environment, autonomous deployment]
source: palantir/raw/talks/aipcon12/aipcon12-02-VtAVHHk44SY.md
corrections: 0
transcript_source: gemini-video
writer_model: gemini-3-flash-preview
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Why We Built Palantir Apollo: Resilient Software at Scale | In the Spotlight at AIPCon 12

## TL;DR
- Chad Wahlquist and Zac Dannelly explain why Palantir created Apollo to continuously deliver and operate resilient software across heterogeneous, multi-environment deployments.

## Outline
1. [00:00-06:49] Full session transcript (audio + visual slides)

## Transcript

### [00:00-06:49] Full session

[00:00] [Intro music and visuals of a dark theater with a spotlight]

[VISUAL @ 00:05]
IN THE SPOTLIGHT
AIPCON 12
© 2024 PALANTIR TECHNOLOGIES INC.

[00:10] **Chad Wahlquist:** So instead of us talking about what is Apollo, why did we create Apollo?

[VISUAL @ 00:15]
ZAC DANNELLY
DEPLOYMENT STRATEGIST

[00:15] **Zac Dannelly:** So one of the things that has been true about Palantir since our founding is that we solve the hardest problems that organizations have. And as we were getting going, those organizations we were working with—global law enforcement, global defense—had the problem not only of connecting their data they had, but to the information they knew about that data, the nouns and verbs as we often call an ontology, but the places they needed to do that all over the world: back of a Humvee, forward operating bases, secure environments, and distributed.

[00:45] And whenever you think about deploying SaaS software, a lot of times I can deploy to five very large multi-tenant environments and distribute to my hundreds of thousands of customers. For us, it looked much more like thousands of environments, all of which on unique hardware, in unique domains. And to manage both the complexity of the types of products we build and deliver via forward deployed engineering, custom and directly for individual customers, and to all those environments, the level of complexity multiplies and exponentially increases.

[01:10] So what Apollo does at its core is manages all of the environments, what we need to—what needs to be true about them, the operating system that ensures secure runtimes—and does that at the scale we need, which is thousands and tens of thousands of times a day. Essentially coming to the core thing I think we'll get into: robots have to do that. It simply can't be humans, and that has been true for us even before we were using any sort of human agent assisted coding or things like that.

[VISUAL @ 01:40]
CHAD WAHLQUIST
ARCHITECT

[01:42] **Chad Wahlquist:** But what we're seeing in the environment where there's a lot of systems going down in the news and everything else, I think people are worried that that is from an attack. And I think what we've seen and proven through that is actually that's because people are trying to get ahead of this and patch, and the landscape for actually deploying their software and patches is actually causing the problem because traditionally in enterprise landscape, it's like months and months to get a patch to production, but we need to do this in hours and days now.

[02:06] **Zac Dannelly:** What we've seen is like this bottleneck frontier moving over time. I think the first thing was just in developing the software that accomplished the task. And you know, with things like agent assisted coding and more developers being able to use wider swaths of their own IT environment development practices, we went—a lot of organizations have been through a bit of that first bottleneck: just writing the code that should do what they expect it to do. 

[02:35] Then the next bottleneck was securing that code. And that was a two-factor where it was both there's more and more literally commits and lines of codes as agents support humans writing it, and adversaries are using more agents to find and go through this, you know, previously almost security through obscurity, the challenge of just how hard it is to exploit code has gone down.

[02:58] If you break up CI and CD, the CD side of that has way less focus, I think, from the deployment and specifically the operation, because even once software is deployed, it doesn't stay static. In a good way, you should be shipping 10,000 times more than you ever were before, but are you delivering, are you implementing 10,000 times more? We see this like bottleneck moving, and at its core, Apollo doesn't view that as a spectrum, it views it as a core piece of the operation as the software is only built so that it can be deployed and implemented.

[03:29] **Chad Wahlquist:** I really think the word, probably I said this on Twitter of like, the word of 2027 is really resilience. The security and the deployment come together of like, I have to build a resilient environment, which is more than just patching.

[03:52] **Zac Dannelly:** I think we would view security as evidence of good deployment, not as the reason you do good deployment. Because kind of the whole point is to your point on resilience: whether one of my systems goes down because I have to roll it back because there's a vulnerability and I have certain compliance that I need to meet, whether it's because something was integrated incorrectly, whether it's because some piece of logic on the back end was incorrectly configured and it's losing us money—whatever the cause of the resilience, it still has the same organizational impact of downtime.

[04:26] And yes, downtime is driven at the moment and there are a lot of things in the security and remediation side. I would sort of view that as, you know, there's a lot of sludge in the pipe that is coming through, but even if I could tell you tomorrow I'm going to snap my fingers and you will start with zero vulnerabilities, step one, an hour from now that will no longer be true. But more importantly, there are gains of alpha in your organization that there is an opportunity cost not to be deploying new capabilities, new assets, new features, new expansiveness when it comes to the breadth of tools you're using.

[04:55] And so I view Apollo and the security points you're making on resilience all as interconnected, but resilience really should define the ability for software—whether your business is internal to software or whether software is an enabler—resilient should be the resilient capability to deliver new capable software continuously, and security is a feature of that, feature sets are a feature of that, and I think that's really a mental model is that should be something that is driving outcomes, not just a defensive posture as valuable as security is.

[05:24] And I think another thing that feeds well into your point of resilience is, you know, sovereignty has been an incredibly big focus of ours recently. And sovereignty usually comes with complexity. You know, all good things come with complexity. And a piece of complexity that comes with sovereignty is many organizations are seeing the value of owning more of their own hardware, owning more of their weights and their inference, and owning more of their boundary.

[05:55] Well, that all comes with more environments, more things you need to manage. The point of Apollo is I'm expecting my code to work. The question is what should that code do? And that's a very different mental model when it comes to writing software versus a defensive posture of how could I get this software to run securely, instead of I'm going to expect it to run securely in an environment where HA is an expected standard, blue-green deployments are the only way things go forward, we're always failing forward, building forward.

[06:18] That mental model shifts a lot of how you think about where you can gain insight, how you can take that insight and turn it into actionable software that drives the alpha of your business. And that's really at the heart of Apollo as an accelerator for this currently, I would call it like the cognitive gap of knowing what I want to do and being able to do it.

[06:40] [VISUAL @ 06:40]
IN THE SPOTLIGHT
AIPCON 12
© 2024 PALANTIR TECHNOLOGIES INC.

[06:49] [End of video]

## Key facts
- Transcribed directly from public YouTube video via Vertex AI Gemini (`ap-yt-transcribe`, `gemini-3-flash-preview`, `fps=0.2`, `medium`).

## Corrections log
- None (raw multimodal transcript preserved verbatim; `[VISUAL @ MM:SS]` tags retained).
