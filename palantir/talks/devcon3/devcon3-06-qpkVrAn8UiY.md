---
event: devcon3
index: 6
video_id: qpkVrAn8UiY
title: "Product Launch: Autopilot | DevCon3"
url: https://www.youtube.com/watch?v=qpkVrAn8UiY
duration: 14:53
session_type: product-launch
speakers:
  - name: Christopher Jeganathan
    role: Palantir Software Engineer
  - name: Anik Roy
    role: Palantir Software Engineer
products: [Autopilot, Foundry, AIP Logic, Automate, Workflow Builder, Workshop, Ontology]
organizations: [Palantir]
summary: Christopher Jeganathan and Anik Roy launch Autopilot at DevCon 3, a development environment for managing, observing and optimizing automation. They describe large agentic state machines of chained automations, then demo Autopilot on a marketing-campaign workflow, showing system preview, object life cycle, LLM telemetry and cost traces, and human action edits from a Workshop application. The demo ends with editing the system safely on a Foundry branch before merging to production.
keywords: [autopilot, agentic state machine, agentic ide, automation, ontology, aip logic, workflow builder, telemetry, traces, foundry branching, workshop, human in the loop, observability]
source: palantir/raw/talks/devcon3/devcon3-06-qpkVrAn8UiY.md
corrections: 16
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Autopilot | DevCon3

## TL;DR
- Autopilot is introduced as an agentic IDE, a new lens on the Ontology for managing, observing and optimizing automations at scale.
- The presenters say Palantir saw a product gap in autonomy and automation at scale, and that users are building large agentic state machines of events triggering other automations.
- The demo shows a system preview, the full life cycle of an object instance (a product campaign), and trace telemetry including LLM call cost and per-step timing.
- Autopilot surfaces where humans still edit in a process, using action edit logs from a Workshop application, to help decide what to automate next.
- Autopilot integrates with Foundry branching, so changes to automations can be tested end to end and released through pull request, approval and merge.
- This is the first launch of the product at DevCon, and the presenters ask attendees for feedback and announce demo pods and a deep dive.

## Outline
1. [00:05-01:17] Introduction: the product gap and agenda
2. [01:17-03:12] Agentic state machines and the Autopilot concept
3. [03:12-05:26] Demo: single agents with AIP Logic and automation
4. [05:26-06:43] Demo: Workflow Builder and orienting in Autopilot
5. [06:43-08:19] Demo: system preview and the object life cycle
6. [08:19-09:36] Demo: telemetry, traces and cost
7. [09:36-12:05] Humans in the system: Workshop, action edit logs and what to automate next
8. [12:05-13:22] Editing safely in production with Foundry branching
9. [13:22-14:53] Key takeaways and call for feedback

## Transcript
### [00:05-01:17] Introduction: the product gap and agenda

[00:05] **Christopher Jeganathan:** Hello, we're here to talk about Autopilot. To do a quick introduction, we started this year and we were talking to users about exactly what we needed to achieve within the platform to make these workflows around automations, and actually working around the Ontology, easier and more clear. I think one thing that became very clear to us as we started to look at the product offering we had was that we had a product gap. There was something that we weren't giving you when it came to autonomy at scale and doing automation itself at scale. And that's hopefully what we're going to introduce with Autopilot. So we're going to start by talking through this concept of an agentic state machine, so what it looks like when you start bringing these automations to scale in the way that Ace [?] was describing. Anik's going to do a live demo of Autopilot and then we'll go through takeaways. So by way of introduction, I'm Jegg.

### [01:17-03:12] Agentic state machines and the Autopilot concept

[01:17] **Christopher Jeganathan:** What is it? What are we trying to solve? If you look back maybe two years ago, we were talking about bringing LLMs to the Ontology and it was for very specific tasks. We might look at summarization. We might look at categorization and we're literally just starting to have the infancy of how can I do optimizations today with large language models. Then with products like Automate, we started seeing how we can do event driven automation on our Ontology. So if something changes in my world, in my described environment, then can I then trigger these automations on top? Can I trigger these LLMs? And the thing that we're now seeing today is how that has scaled to an immense level, where people, and yourself included, are building these enormous what we call agentic state machines. So you have events triggering other events, creating these ginormous chains of automations kicking each other off, until huge processes in your organization are actually being run directly using LLMs in a safe environment. So the one thing we did realize is once you get to this scale, if serendipity is on your side, then maybe you can automate your whole business. But in reality, what you're running is a multiplayer organism of humans and AI running against your organization. And you need to be able to understand the kinetics of that and have a new lens on the Ontology to be able to actually understand, okay, so where should a human be? Where should an AI agent be brought in? And that's what we've brought to life with Autopilot, a new lens on the Ontology and something we've been describing as an agentic IDE. So in the same way you use an IDE to help you refactor, manage, observe code and actually work on how you do incremental change and productionization, our IDE in Autopilot is how do you refactor your organization? How do you look at optimizations in that world? So to bring this to reality, I'm going to pass over to Anik, who's going to do a demo of the current state and Autopilot. So if we could swap over to the laptop, that'd be great.

### [03:12-05:26] Demo: single agents with AIP Logic and automation

[03:12] **Anik Roy:** Cool. Yeah, so let's start with some of the tools that we currently offer in Foundry for developing some of those agents for doing singular tasks. So for the purpose of this whole demo, I'm going to play the role of a marketing manager who is in charge of these product campaigns and wants to inject AI into the workflow to generate campaign emails, social media drafts, email blasts, that sort of thing. So here I have AIP Logic. AIP Logic is a tool that hopefully many of you have used or know about, but it is a tool which lets me kind of use the entire Ontology to generate these single agents to do a specific task. So in this case I have an AIP Logic function which is going to help me draft emails. I can use context from the rest of the Ontology. So in this case I can look at campaign emails that have been previously approved. I can inject that into context. I can then actually debug my logic function. I can see what the LLM gets for a given product campaign. I can see exactly what it receives, exactly what it gives me back and the steps it takes. I can then set up evaluation cases. So I can set up these sort of probabilistic test cases which give me confidence in my logic function as I develop it. And finally in just a few clicks I can create a new automation. This is an automation that will automatically run on every new product campaign and then draft that email for me and write it back into the Ontology. So with a few clicks I've been able to kind of develop confidence in that agent and then deploy it into production. And that's great for developing these singular agents that do these tasks. But like Jake [?] mentioned, what we've seen kind of all of you build really is these much more complex systems composed of lots of automations, lots of functions, lots of agents, etc.

### [05:26-06:43] Demo: Workflow Builder and orienting in Autopilot

[05:26] **Anik Roy:** So let me hop over to this view. This is Workflow Builder. This is an application which lets me see all of the resources in my workflow. So in this case, I have an extension of that logic function that I just showed you where I've got a bunch of different automations doing a bunch of different things. So in this case, I have some automations for creating campaign emails, managing rejections and approvals. I've got a feedback loop in here where the AI kind of tweaks its own outputs. And I have a bunch of different functions and agents and object types and language models in the mix. Obviously, this view is kind of confusing, right? It's hard to know exactly what's going on in this system. It's great for showing me how all the resources are connected, but what I really want to know is how is my data actually moving through the system? How is it moving through all of the different states in my system? And that's exactly why we built Autopilot. So I'm going to jump into Autopilot now, which is a place where I can actually debug, monitor the performance and tweak my system at large. So just to orient ourselves, on the left hand side we have a file tree which kind of shows all of the entities in my system and how they're nested within each other. And on the right hand side I have all my data and I can see in real time how that data is moving through the system, with each of these columns kind of representing a single state in my agentic state machine.

### [06:43-08:19] Demo: system preview and the object life cycle

[06:43] **Anik Roy:** If I hop over to the system preview I can see a bird's eye view of how data is going to or has moved through my system. So I can see here I have some functions which create these product campaigns. I then have automations which review them. I have a rejection manager which kind of decides whether or not the LLM generated things were good enough. And then I have some more subsystems for again drafting those emails, drafting social media posts, and then finally kind of actually sending out those emails after they've been approved. Cool. So, this is great for giving me a bird's eye view, but I actually want to dig in now and debug how my system's performing. I want to make sure things are going well and see what I can improve. One example of a thing I might want to improve is, well, if my AI is rejecting email drafts a bunch of times, I kind of want to see exactly what it's doing and how I can improve that. So, one of the things we've built out in Autopilot is the ability to look at the entire life cycle of your object instances, in this case, the product campaign, from when they are created to how the AI is interacting with it. So in this case, I can see I've got a campaign for a product called Capture Next. This is created at 5:00 p.m. on 22nd. And I can see it's been rejected a bunch of times. So here I can see the entire timeline of that view.

### [08:19-09:36] Demo: telemetry, traces and cost

[08:19] **Anik Roy:** Once I look into the details, I can see exactly what the LLM has been doing and detailed telemetry over the execution of this automation. I'm not going to dig in too much to the telemetry here. We've got a bunch of other folks who are going to show all of the features of some of this work and how it is interacting across the platform. But here I can see I've got an automation that triggers a function, triggers another function. It sends a large prompt to the LLM and then I can see exactly how much that LLM call cost, as well as why it was rejected and the feedback that was generated, on the trace flame graph here. I can also see exactly how long every substep took and then optimize performance based on that. So from here I might have gained some insights that let me actually tweak what this particular function does. But importantly I can also see all of the other traces over time to see exactly what the LLM is doing at any step of the way of the life of the life cycle of this particular product. Cool. So in this system I've got a lot of automations, but obviously like A and J [?] mentioned, humans are super important too. So I'm going to hand over to Jegg to talk a little bit about how we're implementing humans into the system.

### [09:36-12:05] Humans in the system: Workshop, action edit logs and what to automate next

[09:36] **Christopher Jeganathan:** Yes, thank you. So to Anik's point, humans are still important in the world. As we mentioned, you're not going to one-shot replace all of your humans with automations, nor should you. We want to be supporting you both with the workflows that you have in your automates but also where humans are in your process. So in this example that Anik has on the screen, we actually have a Workshop application where humans are managing certain campaign rejections. So if we look at this Workshop application you can see where our automations are actually making mistakes, where I potentially should be bringing evals in. You can see that one of the review states was quotation mark done. If you've been using LLMs, you've probably experienced this at some point where the output hasn't been right. But what's very clear to us is that humans are still very much in the system. And when we're talking about optimization of a system like this, it's great for us to be able to tell you like, oh, this is how you improve your individual automate, but at a broader level, we also want to tell you in your process, what else should you be paying attention to? How can you save time in these workflows? So in the top right of the screen we can see two actions are detected and with the action edit logs we actually do some analysis on top of that in the background to see, okay, so for all the automates that we know that have happened deterministically, what other action edits are happening by other resources in Foundry. So if we accept those then we get a much more holistic picture of what's happening in this process. So despite the fact that we have a huge amount of automation here there is still a very clear manual transition that's happening here, where edits of product campaigns and campaign email drafts are being changed. So now with a view like this we are aiming to give you a place where you can now decide what's the next thing I should invest in. How can I get this step that's taking four days because I have it going through a human team to then take four minutes because it's automatable? And although this will never always be true, you may see edges that you believe should always be human, this should be a really good dashboard for you to understand exactly what the reality of your process is today and visualize what comes next. Now, once you've done this task, the thing that is important is this is a production system. So I'm going to hand over to Anik to describe exactly how we're thinking about how you should then edit these automations in production.

### [12:05-13:22] Editing safely in production with Foundry branching

[12:05] **Anik Roy:** Cool. So we've kind of described how we can monitor, debug, and then look at how humans are interacting with the system, but now we kind of want to change it. We might want to tweak things and we want to make sure that those changes are safe and we can deploy them to production safely. And the way we've done that in Autopilot is integrated with Foundry branching. Foundry branching is a global concept across the whole of Foundry. We kind of showed this off last DevCon, so I won't go into too many details on what Foundry branching is, but one of the things it allows us to do is change our entire workflow in one go and let us test it end to end to ensure that all of the automations, all of the functions and everything kind of perform as we expected to, and we get all the same features in Autopilot as we do on the main branch. So, for this demo, I've got a branch set up with all of my automations and my entire workbench on it. And I can see I've actually submitted a test campaign that has made it through the system. I can see the same details that I would on main. And I can carry out further tests by submitting specific actions to this workbench. Once I've done that, I can then go through the usual branching workflows that you're all used to: create a pull request, get approval from my colleagues, and then merge it to production and release it safely.

### [13:22-14:53] Key takeaways and call for feedback

[13:22] **Christopher Jeganathan:** Cool. Thank you, Anik. Can we jump back over to the slides, please? Cool. So, key takeaways: Autopilot is the IDE for your agentic state machines. As you're elevating your processes, you're starting to bring in more and more automation into your system. To Ash's [?] point, there is something that you need to be able to do, which is manage, observe, and optimize your organization around these things. Otherwise, you kind of lose track of all those resources you're introducing and you lose a sense of what those automations are doing and what the process is. If you've already got to this scale, then I hope you looked at this product and you're like, I kind of need that today. If you haven't, this product will end up being essential for your workflow. Now, the thing that's very exciting for us to be able to do the first launch of this product here at DevCon is the people in this room are the people we want to hear from in terms of how you'd use it, why you'd use it, and more explicitly why you wouldn't use it. So, we're going to be here doing demo pods. We're going to be doing a deep dive, and we want to hear explicitly your feedback. And I get to use this cheesy line, but we want to know why don't you live your life on

## Key facts
| Fact | Value | Time |
|---|---|---|
| Product launched | Autopilot, described as an agentic IDE and new lens on the Ontology | 02:35 |
| Gap addressed | Autonomy and automation at scale | 00:05 |
| Demo scenario | Marketing manager with product campaigns generating campaign emails, social media drafts and email blasts | 03:41 |
| Example object | Product campaign "Capture Next", created at 5:00 p.m. on the 22nd, rejected multiple times | 07:39 |
| Process time example | A step taking four days through a human team could become four minutes if automatable | 11:26 |
| Production editing | Integrated with Foundry branching (shown at the prior DevCon) | 12:05 |
| Launch status | First launch of the product at DevCon | 14:24 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| [00:44] | aentic state machine | agentic state machine | high | Misrecognition of "agentic" |
| [06:43] | agendic state machine | agentic state machine | high | Misrecognition of "agentic" |
| [00:44] | Anick's going to do a live demo | Anik's going to do a live demo | high | Name spelling; matches video description (Anik Roy) |
| [01:17] | automate | Automate | high | Palantir product name (event-driven automation) |
| [03:12] | AIP logic | AIP Logic | high | Canonical product name |
| [05:26] | workflow builder | Workflow Builder | high | Canonical product name |
| [08:19] | LM call | LLM call | high | Acronym misrecognition; context is the LLM call cost |
| [08:19] | hand over to Je | hand over to Jegg | medium | Speaker self-introduces as "Jegg" at 00:05; "Je" is a truncated recognition |
| [09:36] | Ann's point | Anik's point | medium | Name recognition; the other presenter is Anik |
| [09:36] | that an has on the screen | that Anik has on the screen | medium | Name recognition; Anik is presenting the demo screen |
| [09:36] | hand over to an to describe | hand over to Anik to describe | medium | Name recognition; Anik presents the next segment |
| [13:22] | Thank you, An. | Thank you, Anik. | medium | Name recognition; Anik has just finished the demo |
| [00:44] | Ace was describing | Ace [?] was describing | low | Name unclear; kept as heard |
| [03:12] | Jake mentioned | Jake [?] mentioned | low | Name unclear (possibly Jegg); kept as heard |
| [08:19] | A and J mentioned | A and J [?] mentioned | low | Names unclear; kept as heard |
| [13:22] | Ash's point | Ash's [?] point | low | Name unclear; kept as heard |
