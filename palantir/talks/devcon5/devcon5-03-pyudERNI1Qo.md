---
event: devcon5
index: 3
video_id: pyudERNI1Qo
title: Product Launch: AI FDE | DevCon 5
url: https://www.youtube.com/watch?v=pyudERNI1Qo
duration: 15:57
session_type: product-launch
speakers:
  - name: Speaker 1
    role: host who frames the session, asks the "can AI FDE do this?" questions and presents the closing slides
  - name: Speaker 2
    role: presenter who runs the safety-incident demo
products: [AI FDE, AIP, AIP Logic, AIP Evals, Workshop, Ontology, Foundry, Automate]
organizations: [OSHA]
summary: The session launches new capabilities in AI FDE through a running demo. A manual safety-incident triage process at a notional manufacturer is turned into an agent. AI FDE explores the Ontology and OSHA documents, builds an AIP Logic function, writes and runs an eval suite, and debugs it from 90% failing to 90% passing in one iteration. Ontology-linked user feedback is then used by AI FDE to fix failures through evals-driven development, and a second agent is built to ask clarifying questions on vague feedback. The closing slides announce AI FDE creating and editing Workshop applications and Automates, automatic mode switching, smart context management and Solution Design tools.
keywords: [ai fde, aip logic, evals, evals-driven development, agents, workshop, automate, ontology, feedback loop, safety incidents, context management, solution design]
source: palantir/raw/talks/devcon5/transcripts/devcon5-03-pyudERNI1Qo.md
corrections: 9
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: AI FDE | DevCon 5

## TL;DR
- The demo starts from a manual safety-incident triage process (hundreds of incidents per week at a notional manufacturer) and ends with an agent-assisted workflow.
- AI FDE explores the Ontology, reads OSHA regulations, and builds a first-draft AIP Logic function using semantic search and a Use LLM block with a detailed prompt.
- AI FDE wrote a 10-case eval suite and ran it: 9 of 10 test cases failed on the first run (required actions wrong about 90% of the time); after one debugging iteration, 90% passed.
- User rejections with feedback are stored as Ontology objects linked to the incident and the agent execution; AI FDE can use that feedback, add a failing test case to the eval suite, and iterate on the logic function until it passes.
- A second agent, a feedback quality gate, asks users clarifying questions when feedback is vague (such as "this is bad"), built by AI FDE ("agents building agents building agents").
- New AI FDE capabilities announced: create and edit Workshop applications, create Automates, automatic mode switching across the platform, smart context management, and Solution Design tools that draft a plan used as a task list.

## Outline
1. [00:00-02:55] Framing and the manual incident-triage workflow
   1.1 [00:00-00:11] Introduction
   1.2 [00:11-02:55] The incident inbox and building an agent by hand in AIP Logic
2. [02:55-05:17] Building the first draft with AI FDE
3. [05:17-07:54] Evals: writing, running and debugging with AI FDE
4. [07:54-08:57] Agent-first incident inbox
5. [08:57-11:57] Learning from failures in production
   5.1 [08:57-10:57] Feedback loop captured in the Ontology
   5.2 [10:57-12:14] AI FDE fixes failures from feedback (evals-driven development)
6. [12:14-13:39] Vague feedback and the feedback quality gate agent
7. [13:39-15:55] New AI FDE capabilities (slides)
   7.1 [13:59-14:30] Workshop applications
   7.2 [14:30-14:51] Automates
   7.3 [14:51-15:25] Automatic mode switching and smart context management
   7.4 [15:25-15:55] Solution Design tools and closing

## Transcript

### [00:00-00:11] Introduction
[00:00] **Speaker 1:** We're here to talk about building agents that solve meaningful problems for your organization. To do this, we're going to talk about a few new capabilities in AIP. Let's see what this looks like in practice.

### [00:11-02:55] The incident inbox and building an agent by hand in AIP Logic
[00:11] **Speaker 2:** Awesome. Cool. And rather than just naming off these different capabilities, what I want to show you is how, taken all together, I think these capabilities spell out a new paradigm for agentic engineering in AIP. What we're actually going to do is walk up to a totally manual, human-driven process, and with the help of AIP, we're going to build up to a complex, compounding, layered agentic system that actually solves problems for our notional customers and gets better over time.

What you're seeing on the screen here is an incident inbox. For the sake of this demo, we can imagine that we all work at a manufacturing company, and we have safety incidents coming in by the hundreds every week. Those are things like equipment failures and near-misses on the factory floor, the assembly line. It's the job of one of our safety officers, so to speak, to take each of these incidents, hundreds per week, review them and triage them, and figure out: what is the type of incident, what is the severity of this incident, and what are our required next actions? Today, in this manual world, doing this work takes a lot of time and energy.

For an example, here we have this incident. It's about ventilation, and some paint booth is cutting out. If I'm a safety officer, and I'm trying to figure out how to triage this, I might have to review historical incidents that are in my Ontology. I might have to read up on the regulations that I'm bound by, find relevant definitions or any decision trees that I need to read up on. I might need to look at the spec of the part that I'm working with, and figure out what maintenance looks like going forward for this kind of thing. I might need to look at the facility floor plan and understand where this happened, and whether I have any internal processes I need to follow. Only then, after doing all of that research and reasoning, can I come up with a well-informed answer for what is the type of incident, what's our severity here, and what are our required actions?

So let's take a step back. Our goal is to automate this. Let's empower our safety officers with an agent that will amplify their work, abstract away some of this tedious research, and let the safety officers focus on the most thorny, tricky safety incidents. How would I do this today? Well, we're building in AIP, so I'd probably reach for one of my favorite agent building tools, like AIP Logic. That looks something like this. I'd start setting it up: input here will be an Incident object, so I'll pull that in and select it. Then I'll set up an LLM here and write out a system prompt, like: "You are a safety incident triage agent. Come up with incident type, severity, required actions." I need to pull in my data from the Ontology here, of course, so I'll add that.

### [02:55-05:17] Building the first draft with AI FDE
[02:55] **Speaker 1:** Now, hold on. This is not going to be the last time that you hear me say this, but can't AIP do this?

[03:00] **Speaker 2:** Well, I'm glad you asked, because before I came up here, I ran an AI FDE session. I dragged that Workshop I was showing you earlier into AI FDE, and along with it came all of this context from the Ontology. That's the nice thing about building in Foundry: this Workshop is linked to this incident data. Those are linked to relevant regulation. It has the actions that the operators are calling. I gave it a simple prompt. I said: "Here's my data. I've got 50 safety incidents. I've got this documentation from OSHA regulations. I want to automate this process. I'm looking for the type of incident, the severity, required actions. Please build this for me." With just that, AI FDE started decomposing this problem for me. It entered exploration mode and started doing the actual work that I would have had to do to make that prompt better. It's querying the Ontology. It's understanding what the incidents look like. It's seeing patterns in the data: what kind of categories exist. It's reading about the OSHA regulations we have here. Once it has that understanding, it enters logic creation mode, and it uses all of its new tools for building logic functions and creates this nice first draft logic function for me here. Let's click into that and see what it looks like.

[04:12] Great. It takes in an Incident object, but you'll notice a few things are different immediately. It used semantic search to pull in the relevant documentation from OSHA regulations, which is pretty cool. It also wrote a Use LLM block for us. If I scroll in here, you'll see the prompt it made up for me is quite a bit more detailed than that initial prompt that I just came up with. I think building something like this probably would have taken me hours of research and copy-pasting from OSHA regulations. So clearly, AI FDE is a lot more patient than I am, and faster at building logic functions. The great thing about this is that now I have a first draft that's probably better than what I would have come up with in the first place. But as many of you know, when you're building these AI systems, getting to this first draft state is not really the hard part. The hard part is taking your prototype and bringing it all the way to production. At this point, maybe we should test out how it looks to run this function and eyeball the outputs, but honestly, for something so critical that our users want to depend on, we should really be writing evals, and not just eyeballing these outputs.

### [05:17-07:54] Evals: writing, running and debugging with AI FDE
[05:17] Maybe I'll go in here and start writing an eval suite. I'll click into evals, and maybe my goal here is to make sure it's outputting the right severity, classification, and required actions. What I need to do is probably set up a few test cases here and select some incidents. Honestly, I should really be digging into the Ontology to come up with good test cases, but for the sake of the example, I'll select some random ones here. I want to check that it's getting the right thing, so I need to set up an evaluator and an accuracy metric. And so...

[05:45] **Speaker 1:** Hold up. This seems like a lot of work. Can AI FDE do this?

[05:49] **Speaker 2:** I'm glad you asked, because in that very same AI FDE session that I kicked off before this, we can go over there. It didn't just stop at writing the logic function. It knew that we had this historical data from the Ontology, and it then started to write an eval suite. Since it had researched all these incidents, it had a good sense of what good, diverse, representative test cases look like, with different patterns. We can click into that here and see what that eval suite looks like. As you can see, it came up with just 10 representative test cases. They span a variety of different classifications, severities, and expected actions. It set up different accuracy metrics to check if we're getting things right or wrong. And it didn't stop at creating the eval suite. It ran the eval suite, and good thing it did, because on that first run, nine out of 10 test cases failed the metrics. It was getting those required actions wrong about 90% of the time. So even though we came up with that good initial first draft logic function, good thing we wrote evals, because if we had put this in prod, it would have been horrible.

[06:47] AI FDE is smart enough to know that not only can it get eval data, it can continue doing the work of debugging for me. It gets the test case failures. It starts reading the logic execution details. When it has clarification questions, like "Should the test case really be defined this way, or do we actually need to update the logic?", it can ask me for clarification, and I as a dev can start working and collaborating on the spec with the agent. After doing a lot of that work, it comes up with this synthesis: the LLM is categorically over-prescribing actions. Then it translates that learning into an action, saying, "Okay, let me go and refine the prompt with much more precise, restrictive rules." It goes and does that. It can edit logic functions. In a loop, it re-runs the evals. It debugs again, and in only one iteration we go from 90% failing to 90% passing on our tests.

[07:44] So we started with no logic function and just data and a totally manual process. I dragged all that into AI FDE and we're left with an agent that is evals-validated. And we're at this 90% accuracy point.

### [07:54-08:57] Agent-first incident inbox
[07:58] Great. With 90% accuracy, maybe as a dev I'm feeling pretty good about where we're at. It's good enough, at least in my view, to start getting this out to users, start seeing what they think about things, and start speeding up their workflows in the ways we know it can.

[08:14] I'm swapping over here to an updated, agent-first version of this incident inbox, where on the left you see those same incidents. On the right, we now have AI recommendations. Rather than our safety officers having to do all of that tedious research work, we have an agent doing it for them, and they're left reviewing the proposals, accepting or rejecting. If they really want to dig into how the agent did the work that they might have done, they can click into the logic execution and understand what context the agent fetched, all of that stuff. We've basically turned their manual workflow into something that's agent assisted. We feel good about this because it was validated by those evals, based on the historical safety incidents that we had in the Ontology.

### [08:57-10:57] Learning from failures in production
[08:57] Great. But inevitably, we're building agents, we're using AI and these powerful large language models, but we know that they're not perfect. The world also changes underneath our feet. Our data will change. The landscape of our business will change. It's inevitable that at some point our agent will get things wrong, and we're not always going to be just clicking this accept button. So what happens when we do see a failure in prod?

[09:18] Ideally, we don't just let it hang out there and fail on that case every time. We have this as a moment between the AI and the human and their team to learn from that mistake and in the future do better. We want to learn from these failures. I have an example here. We have this repeated failure happening at one of our assembly lines with a door that is falling on someone. It's happened three times in a row. On the fourth trial, it hit someone and hurt them pretty badly, and we tried repairing it, but it didn't work out. You'll notice this agent rated it as SEV_HIGH. If I'm wearing my safety officer hat, I might know that this is actually a SEV_CRITICAL incident, so we should have fixed this right away. We shouldn't have let this happen.

[10:05] The great thing about this is that I've built a feedback loop mechanism into this Workshop. When I reject this proposal, and I'm like, "Oh, this should be critical," I'm left with this prompt to say what went wrong. In this case, I might say something like, "Should be SEV_CRITICAL when it happens three plus times." The great thing about this is that this isn't just some random string text that I'm shouting into the void. We're building in Foundry. We're using the Ontology. This is going to be codified and encoded as an object. It's going to be linked and semantically represented, linked to the incident, linked to the agent's execution. As a developer, when a user submits feedback like this, I can go into my Ontology, read up on what was going wrong, and start debugging my logic function and translating that into how I'm going to test it and fix it. Something like this is great to have.

### [10:57-12:14] AI FDE fixes failures from feedback
[10:57] **Speaker 1:** Well, that sounds like a lot of work. Can AI FDE do that?

[11:01] **Speaker 2:** I'm glad you asked, because AI FDE can do that. You're absolutely right. We can take all of this feedback in the Ontology, point AI FDE at it, and have it go and fix things for us. I have an example here where I took all of that context, the incident data, the same stuff from the Workshop, pointed it at the feedback, and asked it to do this work that I would have done as a dev to fix this for me. It reads up on what a logic function is and what the eval suite is, and it does all of this work of reading feedback and synthesizing what it found: here's what went wrong, here's why I think it went wrong, here's what the user was seeing, and what we should do to fix it.

[11:39] What it does is follow this evals-driven development approach that we've baked into AI FDE, which lets it write a test case in our eval suite, run the evals, see how it's failing, and then continue to iterate, and iterate, and iterate on the logic function until we're left with a passing result, where we take that test case that was previously failing, rooted in that user feedback, and we fix it. That's great, because I've taken this user feedback, and the system is going to compound and learn from our operators. These end users can participate in the development of the system, because they're authoring the spec for us and defining these new rules.

### [12:14-13:39] Vague feedback and the feedback quality gate agent
[12:14] **Speaker 1:** But this isn't really what it looks like when you're working on these kinds of problems. The feedback that I see when you're working on something like this is not as detailed or as actionable as this. It's something like, "This is bad." And then I have to do a bunch of work sitting with the user, figuring out why it's actually bad, drilling into what I need to do to make it actionable, turn it into something I can change the actual logic with.

[12:41] **Speaker 2:** Yeah. But can't AI FDE do that? I had the same idea, and I actually asked AI FDE, what if we had an agent in this process? What if, when we get bad feedback, we could have an agent intercept it and ask the user a clarifying question? I ran with this idea. I threw it into another AI FDE session right before this and gave it the same context, and it went through this evals-driven development approach of building a feedback quality gate agent, ran evals, and iterated in a loop until we got this end logic function, which I wired up into this Workshop. When users now submit bad feedback, we have another agent prompt them to give better feedback: what is the specific thing that makes this bad? In a sense, we use an agent, that's AI FDE, to build this agent, this clarifying question agent, that will teach our human users to give better feedback to this main agent. So we have agents building agents building agents.

### [13:34-15:55] New AI FDE capabilities (slides)
[13:34] **Speaker 1:** Yep. Great. Could we switch back to the slides? All right.

[13:41] What you saw here is a process of going through and layering on these agents to bring automation to one of these workflows. You saw this using the Logic tools and evals to iterate in that loop to get to something that is useful, and also that can automate more and more of that process. We have a few other capabilities to talk through here.

[14:02] The next one is one of the most requested features for AI FDE, and that's the ability to create and edit Workshop applications. With this, you can build on those Ontology primitives and take all of the extensive widgets that are available in Workshop, and have AI FDE create and use applications based on that. This lets you interact with agents because it's built on top of that same Ontology basis.

[14:30] Applications are one way of interacting with your agents, but you also want them to be able to act proactively. AI FDE can now create Automates for you, which let the events that drive your agents trigger them as they're needed. So not only can it create the agent, but it can also connect it up to the relevant events.

[14:51] As we take these building blocks, we really want to increase the kinds of tasks that AI FDE goes after. We've introduced the ability for AI FDE to not just work on one specific task in the platform, but access the whole breadth of the platform with this automatic mode switching that we've deployed, which increases the scale of the kinds of tasks that it can take on. As the kinds of tasks it can take on grows, we also have introduced new capabilities for smart context management that can help it maintain coherence throughout that autonomous session. As it takes these building blocks, it's able to work as an architect to design.

[15:33] Here, it's using its Solution Design tools to come up with a draft plan for how it would implement a workflow. Then it can use that plan as a task list to go and execute and build out each of the pieces of that workflow. We have many more capabilities coming that are rolled out in AI FDE that we're excited to have you try out today at DevCon. That's what we had to show.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Demo scenario volume | Safety incidents arriving by the hundreds every week at a notional manufacturer | 00:11 |
| Test data given to AI FDE | 50 safety incidents plus OSHA regulation documentation | 03:00 |
| Eval suite size | 10 representative test cases | 05:49 |
| First eval run | 9 of 10 test cases failed; required actions wrong about 90% of the time | 05:49 |
| After one iteration | From 90% failing to 90% passing | 06:47 |
| Diagnosed cause | LLM categorically over-prescribing actions | 06:47 |
| Feedback example | Door failure repeated three times, hit someone on the fourth; agent rated SEV_HIGH, should be SEV_CRITICAL | 09:18 |
| Capability | AI FDE creates and edits Workshop applications | 14:02 |
| Capability | AI FDE creates Automates that trigger agents on events | 14:30 |
| Capability | Automatic mode switching across the platform | 14:51 |
| Capability | Smart context management for coherence in autonomous sessions | 14:51 |
| Capability | Solution Design tools draft a plan used as a task list | 15:33 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:11 | AIFDE / AI-FDE variants | AI FDE | high | Canonical name |
| 03:00 | I ran an AIP session / dragged ... into AIP | I ran an AI FDE session / dragged ... into AI FDE | medium | Context: later "that very same AI FDE session" and "AIP started decomposing" refer to AI FDE |
| 02:45 | AIP Logic | AIP Logic | high | Canonical name (case) |
| 04:12 | Use LLM block | Use LLM block | medium | Logic block name kept as heard |
| 05:49 | it can get eval, you know, data | it can get eval data | medium | Disfluency repaired |
| 14:37 | Automates | Automates | medium | Interpreted as the Foundry Automate feature; plural kept as spoken |
| 00:00-15:55 | Speaker labels swapped between transcription chunks | Speaker 1 = host who asks "can AI FDE do this?" and presents slides; Speaker 2 = demo presenter | medium | Raw labels flip from 03:00 to 11:36 and again at 12:14; assignment inferred from who asks versus answers |
| 03:50, 07:40, 11:36 | Repeated overlapping lines | Merged to one copy | high | Chunk-overlap duplicates |
| 09:54 | SEV_HIGH / SEV_CRITICAL | SEV_HIGH / SEV_CRITICAL | high | Severity enum values kept as spoken |
