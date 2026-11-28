# Product Launch: AI FDE | DevCon 5

- **Event**: `devcon5` (#3)
- **URL**: https://www.youtube.com/watch?v=pyudERNI1Qo
- **Duration**: `15:57` (`957`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=5`, `input_tokens=91132`, `output_tokens=6119`)

---

Here is the full, verbatim transcript of the provided video segment:

[00:00] **Speaker 1:** We're here to talk about building agents that solve meaningful problems for your organization. To do this, we're going to talk about a few new capabilities in AIP. Let's see what this looks like in practice.  
[00:11] **Speaker 2:** Awesome. Cool. And rather than kind of just naming off these different capabilities, what I want to show you is how, taken all together, I think these capabilities spell out a new paradigm for agentic engineering in AIP. And so, what we're actually going to do is we're going to walk up to a totally manual, human-driven process, and with the help of AIP, we're going to build up to a, kind of, complex, compounding, you know, layered, agentic system that actually, kind of, solves problems for our notional customers and gets better over time. And so, what you're seeing on the screen here is an incident inbox. So, for the sake of this demo, we can imagine that we all, kind of, work at, like, this manufacturing company, and we have these safety incidents coming in by the hundreds every week. And so, those are things like equipment failures, and near-misses on the factory floor, the assembly line. And it's the job of one of our safety officers, so to speak, to kind of take each of these incidents—hundreds per week—and review them, and triage them, and figure out: what is the type of incident, what is the severity of this incident, and what are our required next actions? And today, in this manual world, doing this work takes, you know, a lot of time and energy. So, for, for an example, like, here we have this incident. It's about ventilation, and some paint booth is cutting out. Um, if I'm a safety officer, and I'm trying to figure out, you know, how to triage this, I might have to review historical incidents that are in my ontology. I might have to go and read up on the, kind of, you know, regulations that I'm bound by, find relevant definitions or any decision trees that I need to read up on. Um, I might need to go and look at, like, the spec of the part that I'm working with, figure out what does maintenance look like going forward for this kind of thing. Um, I might ne- need to, kind of, look at the facility floor plan and understand where did this happen and, like, you know, do I have any internal processes I need to follow? Um, so, only then, after doing all of that research and reasoning, can I really come up with a well-informed answer for what is the type of incident, what's our severity here, and what are our required actions? So, let's take an excep- like, let's take a step back. So, our goal is, let's automate this. Let's empower our safety officers with an agent that will amplify their work, kind of, abstract away some of this tedious research, and uh let the safety officers kind of focus on the most, you know, thorny, tricky safety incidents. So, how would I do this today? Well, we're building in AIP, so I'd probably reach for one of my favorite agent building tools, like AIP Logic. Um, and so, you know, that looks something like this. I'd start setting it up, so like, input here will be an incident object. So, I'll pull that in. Um, and select it, and then I'll, you know, set up an LLM here, and I'll write out a system prompt. So, like: You are a safety incident triage agent. Come up with incident type, severity, required actions. Need to pull in my data from the ontology here, of course. So, I'll add that.  
[02:55] **Speaker 1:** Now, hold on. This is not going to be the last time that you hear me say this, but can't AIP do this?  
[03:00] **Speaker 2:** Well, I'm glad you asked, um, because actually, before I came up here, I ran an AIP session. Um, I dragged kind of that workshop that I was showing you earlier into AIP, and along with it came all of this context from the ontology. That's the nice thing about building in Foundry, because, you know, this workshop is linked to this, you know, incident data. Those are linked to relevant regulation, right? It has the actions that the operators are calling, um, and I gave it a simple prompt. I said: Here's my data. I've got 50 safety incidents. I've got this documentation from OSHA regulations. Um, I want to automate this process. I'm looking for the type of incident, the severity, required actions. Please build this for me. And with just that, AIP started decomposing this problem for me. It entered exploration mode and started doing the actual work that I would have had to do to make that prompt better. It's querying the ontology. It's understanding what the incidents look like. It's seeing patterns in the data, right? What kind of categories exist. Um, it's going on, it's reading on on about the, the kind of OSHA regulations we have here, and then once it has that understanding, it enters
- **[03:50] Speaker 1:** It's seeing patterns in the data, right? What what kind of categories exist. Um it's going on it's reading on on about the kind of OSHA regulations we have here. And then once it has that understanding it enters logi- logic creation mode, and it uses all of its new tools for building logic functions um and creates this nice first draft logic function for me here. Um so let's click into that and see what it looks like.
- **[04:12] Speaker 1:** Great. So it takes in an Incident object, but you'll notice a few things are different immediately. So it used semantic search to actually pull in the relevant documentation from OSHA regulations, which is pretty cool. Um it also wrote a uh kind of Use LLM block for us. If I scroll in here, you'll see the prompt it made up for me is quite a bit more detailed than that initial prompt that I just came up with. I think building something like this probably would've taken me hours of research and copy-pasting from OSHA regulations. Um so clearly, you know, AI FDE is a lot more patient than I am um and faster at building logic functions. Um and so the great thing about this is like, now I have this first draft that's probably better than what I would've come up with in the first place. Um but as many of you know, when you're building these AI systems, getting to this first draft state is not really the hard part. The hard part is actually taking your prototype and bringing it all the way to production. So, at this point, maybe we should actually like test out how it looks like to run this function. Um and s- and maybe eyeball the outputs, but honestly for something like this, something so critical that our users want to depend on, um we should really be writing evals, and not just like eyeballing these outputs.
- **[05:17] Speaker 1:** So, maybe I'll go in here and start uh you know, writing an eval suite. So, I'll click into evals, and maybe my goal here is like, let's make sure it's outputting the right severity, classification, required actions. So, what I need to do is like probably should set up a few test cases here and select some incidents. And honestly, I should really be digging into the ontology to to come up with good test cases, but maybe for the sake of the the example, I'll just, you know, select some random ones here. And I want to check that it's getting the right thing, so I need to set up an evaluator and an accuracy metric. Um and so—
- **[05:45] Speaker 2:** Hold up. This seems like a lot of work. Can AI FDE do this?
- **[05:49] Speaker 1:** I'm glad you asked, because um actually, in that very same AI FDE session that I kicked off before this, um we can go over there, um it didn't just stop at like writing the logic function. It knew that it we had this historical data from the ontology, and it then started to write an eval suite. So, it created an eval suite, and since it had researched all these incidents, it had a good sense of what are like good, diverse, representative test cases that have different patterns. So, we can click into that here and see what did that eval suite that it came up with look like. And um as you can see, it came up with just 10 kind of representative test cases. They span a variety of different classifications, severities, expected actions, right? Um it they uh it set up, you know, different accuracy metrics to check if we're getting things right or wrong. Um and it didn't stop at like creating the eval suite. It ran the eval suite, and good thing it did, because um on that first run of the eval suite, um nine out of 10 test cases failed the metrics. It was getting those required actions wrong, like 90% of the time. So, even though we came up with that good initial first draft logic function, good thing we wrote evals, because if we had put this in prod, it would've been horrible. Um but AI FDE is smart enough to know not only can it get eval, you know, data, it can go and continue doing that work of debugging for me. So, it gets the test case failures. It starts reading the logic execution details. When it has clarification questions about, "Oh, should the test case really be defined this way or do we actually need to update the logic?" It can ask clarification for me, and I as a dev can start working and collaborating on the spec with the agent. Um and then after doing a lot of that work, it comes up with this synthesis for me: the LLM is categorically over-prescribing actions. And then it translates, you know, that learning into an action, saying, "Okay, let me go and refine the prompt with much more precise, you know, restrictive rules." It goes and does that. It can edit logic functions. Um and in a loop, it re-runs the evals. It goes and debugs again, and only in one iteration we go we go from 90% failing to 90% passing on our tests. Um so, we started with with no logic function and just data and a totally manual process. I dragged all that into
- **[07:40] Speaker 1:** 90% failing to 90% passing on our tests.
- **[07:44] Speaker 1:** So, we started with no logic function and just data and a totally manual process.
- **[07:49] Speaker 1:** I dragged all that into AI FDE and we're left with a agent that is evals validated.
- **[07:54] Speaker 1:** And we're at this 90% accuracy point.
- **[07:58] Speaker 1:** Great.
- **[07:59] Speaker 1:** So,
- **[08:00] Speaker 1:** 90% accuracy, maybe as a dev I'm feeling pretty good about where we're at. So, like
- **[08:05] Speaker 1:** it's good enough at least, in my view, to like start getting this out to users, start seeing what they think about things, start speeding up their workflows and ways we know it can.
- **[08:12] Speaker 1:** Um, and so,
- **[08:14] Speaker 1:** I'm swapping over here to a kind of updated agent-first version of this incident inbox, where on the left, you see those same incidents. But on the right here,
- **[08:21] Speaker 1:** we now have AI recommendations.
- **[08:24] Speaker 1:** And, um, you know, rather than our safety officers having to do all of that tedious research work,
- **[08:29] Speaker 1:** we have an agent doing it for them, and they're left kind of just reviewing the proposals, accepting or rejecting. If they really want to dig into how the agent did the work that they might have done, they can go click into the logic execution and understand, you know, what context did the agent fetch,
- **[08:42] Speaker 1:** all of that stuff.
- **[08:43] Speaker 1:** Um, and so,
- **[08:45] Speaker 1:** we've basically turned their manual workflow into something that's actually agent assisted.
- **[08:49] Speaker 1:** Um, so it's great, and we feel good about this because also it was validated by those evals based on those historical kind of safety incidents that we had in the ontology.
- **[08:56] Speaker 1:** Great.
- **[08:57] Speaker 1:** But inevitably, right, we're building agents, we're using AI and these powerful large language models, but we know that they're not perfect, right? And
- **[09:05] Speaker 1:** the world also changes underneath our feet, right? Our data will change. The landscape of our business will change.
- **[09:09] Speaker 1:** Um, and so it's inevitable that at some point, our agent will get things wrong and we're not always going to be just clicking this accept button.
- **[09:14] Speaker 1:** So what happens when we do see a failure in prod?
- **[09:18] Speaker 1:** Well, ideally, we don't just let it hang out there and fail on that case every time. We actually have this as a a moment between the the AI and the human and their team to kind of learn from that mistake and in the future do better, right? We want to learn from these failures. So I have an example here where like essentially,
- **[09:34] Speaker 1:** you know, we have a failure. So the the the instance here is we have this incident essentially. We have this repeated failure that's happening uh at one of our assembly lines with this door that's kind of falling on someone.
- **[09:43] Speaker 1:** Um, it's happened three times in a row. On the fourth trial, it kind of hit someone.
- **[09:47] Speaker 1:** Uh, hurt them pretty badly and we actually tried repairing it, but it didn't work out. Um, and
- **[09:52] Speaker 1:** you'll notice
- **[09:54] Speaker 1:** this agent rated it as SEV_HIGH.
- **[09:56] Speaker 1:** And maybe me, if I'm wearing my sort of safety officer, you know, hat,
- **[09:59] Speaker 1:** I might know that this is actually a SEV_CRITICAL incident, so we should have fixed this like right away.
- **[10:04] Speaker 1:** Shouldn't have let this happen.
- **[10:05] Speaker 1:** Um, so the great thing about this is I've I've actually built a feedback loop mechanism into this workshop. So when I do reject this kind of proposal, and I'm like, oh, this should be critical,
- **[10:14] Speaker 1:** I'm left with this prompt to actually,
- **[10:17] Speaker 1:** you know,
- **[10:18] Speaker 1:** say what went wrong.
- **[10:19] Speaker 1:** And so in this case, I might say something like, "Okay, should be
- **[10:23] Speaker 1:** SEV_CRITICAL
- **[10:25] Speaker 1:** when
- **[10:26] Speaker 1:** it happens
- **[10:27] Speaker 1:** three plus times."
- **[10:28] Speaker 1:** Um, and I think the great thing about this is this isn't just some random string text that I'm kind of like shouting into the void,
- **[10:34] Speaker 1:** right? We're building in Foundry. We're using the ontology. This is going to be codified and encoded as an object. It's going to be linked
- **[10:40] Speaker 1:** and semantically represented, you know, linked to the incident,
- **[10:43] Speaker 1:** linked to the agent's execution.
- **[10:45] Speaker 1:** And so, as a developer, when a user submits feedback like this, I can kind of go into my ontology. I can read up on what was going wrong. I can start debugging my logic function and translating that into how I'm going to test it and fix it. So,
- **[10:55] Speaker 1:** something like this is actually like great to have.
- **[10:57] Speaker 2:** Well,
- **[10:57] Speaker 2:** that sounds like a lot of work. Can AI FDE do that?
- **[11:01] Speaker 1:** I'm glad you asked.
- **[11:03] Speaker 1:** Um, because actually,
- **[11:04] Speaker 1:** um,
- **[11:05] Speaker 1:** AI FDE can do that. You're absolutely right. Um, we can actually,
- **[11:08] Speaker 1:** you know, take all of this feedback in the ontology and point AI FDE at it and have it go and fix things for us.
- **[11:14] Speaker 1:** So,
- **[11:15] Speaker 1:** I have an example here where I kind of just took all of that context, right, the the incident data, the same stuff from the workshop, and pointed it at the feedback and I asked it to basically
- **[11:22] Speaker 1:** do this work that I would have done as a dev to fix this for me. So, it goes, it reads up on what is a logic function, what is the eval suite, it does all of this work of reading feedback and synthesizing, basically,
- **[11:32] Speaker 1:** what it found. Here's what went wrong. Here's why I think it went wrong.
- **[11:36] Speaker 1:** Here's what the user was seeing, and and what we should do to fix it. And so, what it does is it
[11:37] here's what the user was seeing, and, and what we should do to fix it.  
[11:39] And so what it does is, is it follows this evals-driven development approach that we've kind of baked into AI FDE, which  
[11:44] essentially lets it write a test case in our eval suite,  
[11:47] run the evals, see how it's failing, and then continue to iterate, and iterate, and iterate on the logic function  
[11:52] until we're left with a passing result where we actually take that test case that was previously failing, rooted in that user feedback,  
[11:59] and we fix it.  
[12:00] Um, and so,  
[12:01] that's great because  
[12:03] I've taken this user feedback, and the system is actually going to compound, and it's going to learn from our operators. These end users can participate in the development of the system in a way because  
[12:11] they're kind of authoring the spec for us and defining these new rules.  

[12:14] **Speaker 2:** But this isn't really what it looks like when you're working on these kinds of problems. Like, the feedback that  
[12:20] I see when you're working on something like this is not something that's as detailed as- or as actionable as this. It's something like,  
[12:26] "This is bad."  
[12:28] Uh, and so then I have to do a bunch of work of sitting with the user, figuring out  
[12:33] why it's actually bad, drilling into what I need to do to, um, get the- make it actionable, turn it into something I can change the, you know, actual  
[12:41] **Speaker 1:** Yeah.  
[12:41] **Speaker 2:** logic with.  

[12:41] **Speaker 1:** But can't AI FDE do that?  
[12:44] Because, um, I had the same idea,  
[12:46] and actually, I asked AI FDE basically, what if we had an agent in this process?  
[12:51] What if when we get bad feedback, we could have an agent intercept it and ask the user a clarifying question?  
[12:56] I'd kind of ran with this idea. I threw it into another AI FDE session right before this.  
[12:59] Kind of gave it the same context,  
[13:01] and it kind of went through this evals-driven development approach of building a feedback quality gate agent,  
[13:06] ran evals, kind of iterated in a loop, right, until we got this end logic function, which I had wired up into this workshop.  
[13:12] And so, when users now submit bad feedback,  
[13:16] we have another agent prompt them to give better feedback,  
[13:18] right? What is the specific thing  
[13:20] that makes this bad?  
[13:21] Um, and so, you know,  
[13:23] in a sense, we use an agent, right, that's AI FDE, to build this agent, this clarifying question agent, that will teach our human users to kind of give  
[13:29] better feedback to this main agent,  
[13:32] right? So we have agents building agents building agents.  

[13:34] **Speaker 2:** Yep.  
[13:35] Great. Could we switch back to the slides?  

[13:39] All right.  
[13:41] So, what you saw here is a process of going through and layering on these agents to bring automation to one of these workflows. You saw this using the Logic tools and, uh, evals to iterate in that loop to get to something that is useful, and then also,  
[13:56] uh, can automate more and more of that process.  
[13:59] We have a few other capabilities to talk through here.  
[14:02] The next one is one of the most requested features for AI FDE, and that's the ability to create and edit Workshop applications.  
[14:10] So,  
[14:11] with this, you can build on those ontology primitives and take all of the extensive widgets that are available in Workshop,  
[14:19] and use them, and have AI FDE create and use, uh, applications based on that.  
[14:24] This lets you interact with agents because it's built on top of that same ontology basis.  
[14:30] Applications are one way of interacting with your agents, but you also want them to be able to act proactively.  
[14:37] AI FDE can now create Automates for you,  
[14:40] which let the events that drive your agents trigger them as they're needed.  
[14:45] So, not only can it create the agent, but it can also connect it up to the relevant events.  
[14:51] As we take these building blocks, we really want to increase the kinds of tasks that AI FDE goes after.  
[14:58] So, we've introduced the ability for AI FDE to not just work on one specific task in the platform, but really access the whole breadth of the platform  
[15:06] with this automatic mode switching that we've deployed, which increases the scale of the kinds of tasks that it can take on.  
[15:13] As the kinds of tasks it can take on grows, we also have introduced new capabilities for smart context management that can help it maintain coherence throughout that autonomous session.  
[15:25] As it takes these building blocks, it's able to work as an architect to design
- **[15:33] Speaker:** Here, it's using its Solution Design tools to come up with a draft plan for how it would implement a workflow.  
- **[15:40] Speaker:** And then it can use that plan as a task list to actually go and execute and build out each of the pieces of that workflow.  
- **[15:47] Speaker:** We have many more capabilities coming uh that are rolled out in AI FDE that we're excited to have you try out today at DevCon.  
- **[15:55] Speaker:** That's what we had to show.
