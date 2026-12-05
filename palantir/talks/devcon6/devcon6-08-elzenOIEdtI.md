---
event: devcon6
index: 8
video_id: elzenOIEdtI
title: "Product Launch: DevX: SuperRepo & Agent Development | DevCon 6"
url: https://www.youtube.com/watch?v=elzenOIEdtI
duration: 17:24
session_type: product-launch
speakers:
  - name: Ramzi Karam
  - name: John
    role: Colleague of the presenter who previewed SuperRepo at the last DevCon (brief interjection)
products: [Foundry, Ontology, SuperRepo, Embedded Ontology, OSDK, Workshop, Marketplace, Foundry CLI]
organizations: [Palantir, GitHub, CircleCI]
summary: The presenter introduces SuperRepo, a monorepo that defines the whole application stack (Ontology objects, links, functions, actions, front end and agents) in code, built on top of the Ontology. A local embedded Ontology written in Rust gives a fast developer loop for humans and coding agents without waiting for CI. A live incident-triage demo adds a service object, a foreign key and agent changes, with some live hiccups. SuperRepo is in beta for DevCon users and reaches customer stacks by the end of the month; pipelines, an agent SDK and Python are still to come.
keywords: [superrepo, developer experience, monorepo, ontology as code, embedded ontology, rust, developer loop, osdk, coding agents, foundry deploy, marketplace, incident triage, worktrees, canary sessions]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-08-elzenOIEdtI.md
corrections: 10
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: DevX: SuperRepo & Agent Development | DevCon 6

## TL;DR
- SuperRepo is now available in beta for DevCon users and will be available on customers' own stacks by the end of the month.
- It is a monorepo in which you define Ontology objects (new or imported), functions, actions and front-end applications, and it inherits security, resource management and observability from the platform.
- It is built on top of the Ontology, so objects published from SuperRepo can be reused by other teams in Workshop applications, automations or analytics.
- A local embedded Ontology in Rust lets developers and AI agents change the schema, functions and front end and test with mock data locally, without waiting for CI.
- Deployment is done with a foundry deploy command, locally or in CI, to as many stacks as desired; GitHub with CircleCI is also supported.
- Current status: agent definitions work today with third-party harnesses; an agent SDK is coming soon; TypeScript function editing is the focus with Python coming; pipelines are not yet available.

## Outline
1. [00:00-00:36] Introduction
2. [00:36-03:55] The application stack and the developer loop
   2.1 [00:36-01:50] The stack: pipelines, Ontology, functions and actions, UI, agents
   2.2 [01:50-03:55] Developer loops and the SuperRepo announcement
3. [03:55-05:55] What SuperRepo is
4. [05:55-08:04] The developer loop: local embedded Ontology, hosting and deployment
5. [08:04-11:30] Demo: incident triage tool
   5.1 [08:04-09:13] The triage agent
   5.2 [09:13-11:30] Adding a service object and links
6. [11:30-15:31] Demo: making the agent aware of services
7. [15:31-17:24] Status, roadmap and closing
   7.1 [15:31-15:56] Parallel worktrees
   7.2 [15:56-16:52] What is available today
   7.3 [16:52-17:24] Feedback and canary sessions

## Transcript

### [00:00-00:36] Introduction
[00:00] **Ramzi Karam:** Good morning, everyone. As you've heard all this morning, we're giving you a lot of very exciting tools to build agents in production. I want to take a few minutes of your time to talk about the experience that underlies all of this, which is the developer experience. It applies to agents, but also to all your regular development. The spoiler is in the title: that's what we call the SuperRepo. My colleague John, who's standing at the back there, gave a quick sneak peek of SuperRepo at the last DevCon.

[00:32] **John:** And that's developers, developers, developers, developers, developers! Thank you!

### [00:36-03:55] The application stack and the developer loop
[00:36] **Ramzi Karam:** He may have borrowed this from someone who's a bit more famous, but I think that's how much we care about developers at Palantir. This time I want to talk to you about what's available to you today in terms of SuperRepo, and how it ties into agentic development and all of the features that you can leverage there.
[00:36] **Ramzi Karam:** Before we do this, let's take a quick step back. You're building an application stack, or a new workflow that you're trying to automate within Foundry. The way you usually do this is you start with pipelines. You get all of your data in and ingest that. On top of this, you start adding some structure, so you build your Ontology. You define some objects and links between them. Once you do this, you have a correct schema. You go ahead and try to implement logic on that Ontology, and this is where you author functions and then expose them through actions. Once you have all of this ready, you add something on top of it: a UI, whether that's a Workshop application or something that you built using the OSDK and, let's say, a React app. And then, increasingly, and we're here to talk about agents as well, agents are also a user of the rest of the stack, but also something that sits next to it, at the front-end layer at some points. Either it's an agent that's operating your Ontology and operating your workflow, or it's something that you, as a user, interface with your stack through. That entire stack is incredibly powerful and standalone, full-stack on its own, but it's really powerful because it plugs into the rest of the Foundry ecosystem. For free, you usually get all of the resource management, security, markings and deployability throughout the entire stack.

[00:36] **Ramzi Karam:** On the developer platform team, we often speak about developer loops. What I mean by that is: let's say you have an existing application; what does it take for you, as a developer, to go from an idea, to implementing it in the Ontology, changing your schema, propagating that to functions and actions, and then propagating that all the way to the front-end application that your users are interacting with? Our goal is to make that developer loop as fast as possible. That matters for developers, but it matters tenfold or a hundredfold for agents, meaning coding agents that are trying to operate on your stack and iterate on new ideas. That loop matters more. We don't want you to have to jump between applications at every layer, or wait, if I make a change at one layer and then try to implement it somewhere else, for CI to run in between. That slows down your developer loop. Often, development is not linear. You don't know exactly what your Ontology is going to look like before you go and implement the front end. You discover it iteratively over time, back and forth. It's a very messy process where you have to go back and forth between applications. We're going to try to solve that, and the way we're solving it is by condensing this entire stack into what we call the SuperRepo. I'm very pleased to say that SuperRepo is now available in beta for DevCon users, and it's going to be available to all of you on your own stacks by the end of this month.

### [03:55-05:55] What SuperRepo is
[03:55] **Ramzi Karam:** What's a SuperRepo? The naive version of this is that it's a monorepo that lets you do all of the above. You can define objects in code and define all of your Ontology there, but you can also import objects that already exist, so you don't have to start from scratch. You can just type an import of an existing object and we'll codegen that in code. It also lets you define functions and actions, and the front-end applications, all within the same repository. You do that while leveraging the rest of the platform, so you get security, resource management, observability and all of that for free.

[04:32] **Ramzi Karam:** In the last stages, there is no point building an application if you can't deploy it. What you'll be able to do is deploy to production directly from the SuperRepo, and we'll create all of those resources for you from that single monorepo.

[04:47] **Ramzi Karam:** The way to think about SuperRepo is that this is how we're defining DevX, and the DevX strategy for the next few years. All of the capabilities that you've heard about this time, and possibly at future DevCons, will be part of SuperRepo. In the future you'll be able to define automations and agents, and build pipelines. Anything that you can do in the platform should be definable through the SuperRepo.

[05:09] **Ramzi Karam:** Importantly, SuperRepo is built on top of the Ontology. It's not just a full-stack framework standing on its own; it really leverages the rest of the platform and the rest of the Ontology. Concretely, let's say your team is a team of developers building agents, the Ontology in code, your functions in code, everything in code, with your full code stack. We still want you to be able to publish those objects and have someone else on another team leverage the same objects, actions and Ontology by building Workshop applications, or automations, or maybe analytics on that. We don't want those to be separate concepts. We want them all to be compounding on top of each other.

### [05:55-08:04] The developer loop: local embedded Ontology, hosting and deployment
[05:55] **Ramzi Karam:** Maybe I'll jump to a demo to show you what that means concretely, but before I go there, very quickly: if you have any questions about any of those blocks, take a picture and ask me about it over the next two days.

[06:07] **Ramzi Karam:** The reason I said the naive definition of SuperRepo is that it's a monorepo that lets you define your Ontology as code and everything else together is that I think it's a lot more than that. It's about the developer loop that comes with it. We rebuilt our entire developer stack around a local embedded Ontology in Rust that runs on your machine, that you can develop against, and that you can run test cases and integration tests against as well. I'll show you in a second what that looks like. AI agents can leverage that as well. You can give an idea for a feature, start from the Ontology, and the agent can make the Ontology change, see it in functions, see the front end, and test all of that using mock data, all locally, without having to wait for processes in between. That means you don't have to wait for any external systems or CI checks to make a quick change, discover that you made a mistake, go back and do that change again, back and forth, back and forth.

[07:05] **Ramzi Karam:** We're building all of that with first-class, integrated, standard developer tools. You'll be able to host all of the SuperRepo and deploy it through first-class integrations in the platform. But let's say your team already has a GitHub setup with your own CircleCI, and you're opinionated about that. You'll also be able to do SuperRepo in there, then publish to the platform and still leverage everything else that comes with it.

[07:30] **Ramzi Karam:** The last bit is deployment through Marketplace. We don't believe there's a good pro-code developer experience without a good pro-code DevOps experience, so we don't want you to build a SuperRepo and then have to go click through UIs to deploy it. Using just a foundry deploy command, whether you run that on your local machine or in CI, you'll be able to deploy your application to as many stacks as you want. Does that sound exciting? Do you want to see a quick demo? All right, I'll jump to my laptop.

### [08:04-11:30] Demo: incident triage tool
[08:07] **Ramzi Karam:** Okay. This is a notional demo of an incident triage tool that I built for my team. It's a very simple one. You'll see we have a bunch of tickets here, and if you've been on call at some point, you probably know that you get a bunch of dumps of stack traces and messages in those tickets, and some metadata that's not filled in, because who has a lot of time for that? What I built here is a quick agent that I'm going to trigger. It looks at this ticket. It's an agent that runs in the platform, and it analyzes a bunch of information and makes tool calls that get me my on-call schedules and who's responsible for that part of the stack. It decides a severity, decides who the on-call person is based on what they work on, and triages from the stack trace.

[09:02] **Ramzi Karam:** All of that is built in a SuperRepo. You can see the code here, from the front end to the Ontology to the back end that underpins it. It's all defined in this SuperRepo. This is the front-end view, but I wanted to show you the guts of it.

[09:18] **Ramzi Karam:** What does my Ontology look like behind this? If I pull back the curtain on my application, I have this view, which is my backdoor or admin view of what my Ontology looks like. You can see I have two concepts in my world: the engineer and the incident, linked by an assignment link between those two objects. If you notice those tickets, I have the service field that's not being filled, and my agent doesn't know how to triage my tickets to my services. That's because I don't have the concept of a service within my world. My Ontology does not know about services, and that's what we're going to implement very quickly.

[09:59] **Ramzi Karam:** If I go back to my code, I have this `ontology.mts` file that defines my Ontology in code. I can do this programmatically, in a loop, or with an agent, whatever you'd prefer. What I'm going to do is come here and uncomment the service object. If I go back to my Ontology admin view, it will automatically update. It's not just reading the code in this case; it's reading the Ontology back end that's running locally and reflecting that state of the world here. I can see very quickly, now I have services. We know about services, but they're disconnected. What do I do about that? I have to add links, of course. I link services to incidents, but I also link services together, because they're interconnected and have dependencies. I just need to define a foreign key on the incident object.

[10:59] **Ramzi Karam:** What we should see in a second is that, under the hood, we're entirely regenerating your OSDK. We're regenerating your OSDK, changing the development server, changing your schema there, and then reloading your seed data so that you can quickly test your code changes and test your application live as it's going. I think that's a neat way of visualizing everything that's happening under the hood of my application. Cool. Now I have different objects. I have services, and they get linked to incidents.

### [11:28-15:31] Demo: making the agent aware of services
[11:28] **Ramzi Karam:** How do I make my agent aware of them? If you've noticed, when I added the service object and the foreign key on the incident, I get an error in my editor that says the service ID is missing from my triage agent. That's a neat way of showing that because I have all of those concepts within this SuperRepo, when I make a change, my editor and my linter rules can tell me, "Hey, you added the service concept to the triage function, but you haven't handled this in your agent." I go there, I click here, and it tells me this is my triage agent. It's also defined in my SuperRepo, and I can add that connection between services and agents. I'm going to do this very quickly. I have a prompt here that's pre-saved, and it tells my agent to assign services based on the root cause and by analyzing the stack trace. I also have a tool call that gets my service topology between the different services. What I'm doing here is using a third-party harness. You can bring any harness you want to build an agent within the SuperRepo, and it will also have first-class support for the agent SDK and everything that Natasha [?] and everyone else spoke about today.

[11:30] **Ramzi Karam:** Very quickly, I'll define those services, and this is the error in question: my triage decision was missing the service concept that I added in my Ontology and my action, but I never updated my agent to do this. If we go there and close this, I should be able to take a ticket and triage it very quickly, and hopefully my agent should now be aware of services and show me the service view. Oh, one step that I forgot about: I don't have any seed data. If we go back to this view, you'll notice I have three objects, but zero objects for my services. That's because I never went to my services.mts [?], which exists in my Ontology seed data folder, and I never added those. I need those for tests and integration tests. I can just go here and uncomment those as well, and the service object. Ideally I should then see a change that tells me I have those objects reloaded within my local embedded Ontology.

[11:30] **Ramzi Karam:** Let's go back and run this again. If I triage the login latency ticket, ideally I should get that correctly triaged to my auth system. I think I like this service view. What happened? It seems I made a mistake in my code, which happens sometimes. Let's see where I did that. Probably didn't write the service down. Cool, we can re-triage this service. Again, those mistakes happen often during the development process. Still having a problem with that. The idea here is... well, we can skip this. That was the last part of the demo, and I can show you that it works in a few minutes. The idea is that I get this quick feedback and this quick developer loop across those different stages. What I did there is I didn't have to go and add that service object to my Ontology manually, then define my function, and then define the front end for it. I can do this all within the SuperRepo.

### [15:26-17:24] Status, roadmap and closing
[15:26] **Ramzi Karam:** If I notice that there's a mistake, or I notice there's a link missing, I'll go debug this in a second, but I can do that quick development, or I can ask my local coding agents. What I like about this is that I get to spin up 20 worktrees, for example, and explore different ideas in parallel, and they don't conflict with each other because they're all running locally against a local embedded Ontology. Then I get to merge all this together. If you go back to the slide: that whole application stack is available to you in a SuperRepo, and you'll be able to get access to this at this DevCon.

[16:05] **Ramzi Karam:** Those are the concepts that are available today. Pipelines are not yet available, but they're coming in the future. Most importantly, you get to leverage the entirety of the stack, rather than just one component of it. Agent definitions: you get to do that today with third-party harnesses, and an agent SDK is coming soon. We've focused heavily on TypeScript function editing, but Python is also in the works and coming very soon. You'll also be able to define automates, which we think are particularly important for anyone here doing automatic workflows within your enterprise. You'll be able to do that entirely with agents, automates and objects together within your SuperRepo. Longer term, as I said earlier, you should think about this as our DevX strategy, so you'll get more coverage over time.

[16:52] **Ramzi Karam:** That gets me to my last point. We started this SuperRepo idea and built conviction for it by talking to developers at a previous DevCon. It's really important that when you come, you grab us and talk to us. We have three canary sessions running. The entire SuperRepo team is here at this DevCon, so grab us and tell us what you like about it and what you hate about it, and hopefully we will work on fixing and adding those features. Thank you, everyone.

## Key facts
| Fact | Value | Time |
|---|---|---|
| SuperRepo availability | Beta for DevCon users now; on customers' own stacks by the end of the month | 03:50 |
| Local runtime | Embedded Ontology written in Rust running on the developer's machine | 06:18 |
| Deployment | foundry deploy command, locally or in CI, to as many stacks as wanted, via Marketplace | 07:30 |
| External CI support | GitHub with CircleCI can host SuperRepo, then publish to the platform | 07:11 |
| Demo Ontology | Engineer and Incident objects linked by an assignment link; Service object added with foreign key on Incident | 09:30 |
| Parallel exploration | 20 worktrees run locally against the local embedded Ontology | 15:37 |
| Not yet available | Pipelines; agent SDK coming soon; Python function editing coming very soon | 16:05 |
| Feedback channel | Three canary sessions running; the whole SuperRepo team is at DevCon | 17:03 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:00 | Speaker / Speaker 1 / Presenter | Ramzi Karam | medium | Only one presenter speaks; the raw overlap segment labels him Ramzi Karam |
| 00:32 | John | John | medium | Interjection by a colleague named by the presenter; not otherwise identified |
| 00:36 | passage 00:36-03:50 | split into paragraphs under 00:36 | high | Source has only the 00:36 and 03:50 timestamps for this passage; no finer timing invented |
| 03:50 | duplicated lines "is going to be available to all of you ... end of this month" | single copy kept | high | Chunk overlap |
| 04:58 | devic strategy | DevX strategy | high | Context: "DevX strategy" earlier at 04:49 |
| 11:30 | segment 11:30-15:30 duplicated overlap, plus 15:20 repeat | one copy kept | high | Chunk overlap removed |
| 11:30 | Natasha | Natasha [?] | low | Name of another DevCon speaker, not verifiable here |
| 11:30 | services, MTS | services.mts [?] | low | Spoken file name; matched to the ontology.mts naming |
| 11:30 | five objects, three objects | three objects | low | Speaker self-corrected; count unclear |
| 16:46 | devic | DevX | high | ASR |
