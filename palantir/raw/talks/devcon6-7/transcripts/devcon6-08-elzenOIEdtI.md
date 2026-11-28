# Product Launch: DevX: SuperRepo & Agent Development | DevCon 6

- **Event**: `devcon6` (#8)
- **URL**: https://www.youtube.com/watch?v=elzenOIEdtI
- **Duration**: `17:24` (`1044`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=5`, `input_tokens=98969`, `output_tokens=5897`)

---

Here is the verbatim transcript of the designated video segment:

[00:00] **Speaker:** Good morning, everyone. Um, so, as you've heard all this morning, um, we're giving you a lot of very exciting tools to build agents in production. Um, and I want to take a few minutes of your time to talk about the experience that underlines all of this, which is the developer experience, um, that applies to agents, but also to your all your regular development. Um, now, th- the spoiler is in the title. That's what we call the SuperRepo. Um, and my colleague, John, who's standing at the back there, gave a quick sneak peek of SuperRepo um at the last DevCon. Um,
[00:32] **John:** And that's developers, developers, developers, developers, developers! Thank you!
[00:36] **Speaker:** He may have borrowed this from someone who's a bit more famous, but I think that that's how much we care about developers um at Palantir. Um, and so, uh uh and I think, like, what I want to do this time is talk to you about what's available to you today um in terms of SuperRepo, but also how it ties into agentic development um and all of the features that you can leverage there. Before we do this, let's take a quick step back. So, you're building an application stack, um or a new workflow that you're trying to automate within Foundry. Um, the way you usually do this is you start with pipelines. You get all of your data in, ingest that. And then on top of this, you start adding some structure. So, you build your ontology. Um, you define some objects and links between them. Um, and once you do this, you have a correct schema. You go ahead and try to implement logic into that on- that ontology. Um, and this is where you author functions and then expose them through actions. Um, and once you have all of this ready, um, you try to add something on top of it. So you're like you're adding a UI, whether that's a Workshop application or something that you built in, you know, using the OSDK and, let's say, React app. Um, and then, increasingly, we're we're here to talk about agents, as well. Um, and so agents are also a user of the rest of the stack, but also something that sits next to it, um, at the front-end layer at some points. So, either it's an agent that's operating your ontology and operating your workflow or it's something that um you, as a user, is is interfacing with your stack through this agent. Um, and so that entire stack is incredibly powerful, but and it's standalone and full-stack on its own, but it's really powerful because it plugs into the rest of the Foundry ecosystem. And so, for free, you usually get all of this kind of like resource management, and security, and markings, and deployability of this through the entire um throughout the entire stack. Now, on the developer platform team, we often speak about developer loops. Um, and so what I mean by that is what does it take for you, as a developer, let's say you have an existing application, to go from an idea to then implement it in the ontology, change your schema, uh propagate that functions and actions, and then propagate that all the way to the front-end application that your users are interacting with? Um, and our goal really is to make that developer loop as fast as possible. That matters for the developers, but it matters like tenfold or a hundredfold for agents. Um, so coding agents that are trying to operate on your stack and it- iterate on new ideas, um that that loop matters more. And so what we want is we don't want you to um have to jump between applications at every layer or wait between um if I make a change at one layer, and then I go and try to implement it somewhere else, I have to wait for CI to run in between those. Um, so that's something that we don't like because that kind of like slows down your developer loop. Um, and often, development is not linear. So what you do is you don't know exactly what your ontology is going to look like before you go and implement the front end. You discover it iteratively over time, and and back and forth. Um, and it's a very messy process where you have to go back and forth between applications. A- And so what we're trying to do was we're going to try to solve that. Um, and the way we're solving that is by condensing this entire stack into what we call the SuperRepo. Um, and I'm very pleased to say that SuperRepo is now available in beta for DevCon users, um and it's going to be available to all of you at your own stacks by the end of this month. So, what's a SuperRepo? Well, the naive version of this is that it's a monorepo
[03:50] **Speaker 1:** is going to be available to all of you at your own stacks by the end of this month.  
[03:55] So, what's a SuperRepo?  
[03:57] Well,  
[03:58] the naïve version of this is that it's a mono repo that lets you do all of the above.  
[04:02] And so you can define objects in code,  
[04:05] define all of your ontology there,  
[04:08] but you can also import objects that exist, so you don't have to start from scratch. You can just type import of an existing object, and we'll code gen that for you  
[04:15] in code.  
[04:16] It also lets you you know the define functions and actions, and also the front end applications, all within the same repository.  
[04:23] And then, you do that by also leveraging the rest of the platform. So, you get security, and resource management, and observability, and all of that for free.  
[04:32] And in the last stages,  
[04:34] there is no point building an application if you can't deploy it.  
[04:37] Um so what you'll be able to do is also deployed production  
[04:40] directly from the SuperRepo, and what we'll do is we'll go create all of those resources for you from that single mono repo.  
[04:47] Now  
[04:49] the the way to think about SuperRepo is that this is the way that we're defining DevX for us and the DevX strategy for the next few years.  
[04:54] And so all of the capabilities that you've heard about this time, and possibly at future DevCons, will be part of SuperRepo.  
[05:00] So, you'll be able to define like in the future automations and agents. You'll be able to build pipelines, anything that you can do in the platform should be defined through the SuperRepo.  
[05:09] And  
[05:10] and I think importantly, what SuperRepo is, is it's built on top of the ontology.  
[05:14] So, it's not just about having a full stack framework  
[05:18] standing on its own.  
[05:19] It really is leveraging the rest of the platform and the rest of the ontology.  
[05:24] So, what I mean by that concretely is let's say your team  
[05:27] is a team of developers, you're building agents, you're building the ontology in code, your functions in code, everything in code, and you have your full code stack. We still want you to be able to publish those objects  
[05:36] and have someone else on another team leverage the same objects, and actions, and your ontology,  
[05:42] by building workshop applications, or automations, or  
[05:46] maybe an analytics on that. We don't want those to be separate concepts. We want them all to be  
[05:51] compounding on top of each other.  
[05:53] So, le- let's  
[05:55] maybe I'll jump to a demo to show you what that means concretely,  
[05:58] but  
[05:59] before I go there, maybe like very quick,  
[06:01] and if you have any questions about any of those blocks, take a picture, ask me about it over the next two days.  
[06:07] So, the reason I said  
[06:09] the naïve definition of SuperRepo is that it's a mono repo that lets you define your ontology as code and everything else together,  
[06:14] is because I think it's a lot more than that.  
[06:16] It's about the developer loop that comes with it.  
[06:18] So, what we did is we rebuilt our entire developer stack  
[06:22] through a local embedded ontology in Rust that runs on your machine,  
[06:26] that you can develop against it,  
[06:28] and that you can test, run test cases, integration tests against that as well.  
[06:31] And I'll show you in a second what that looks like.  
[06:34] And  
[06:36] and and so AI agents can leverage that as well.  
[06:40] So, you can  
[06:41] just give an idea for a feature,  
[06:43] start from the ontology, it can make the ontology change, see it in functions, see the front end,  
[06:47] and then be able to test all of that using mock data  
[06:50] all locally without having to wait for processes in between.  
[06:53] So, that means that you don't have to wait for any external systems, or CI checks,  
[06:57] to be able to like make a quick change, discover that you made a mistake, go back, do that change again, and do that back and forth, back and forth.  
[07:05] And and what we're trying to do is we're building all of that with a first class, kind of like integrated,  
[07:11] developer standard tools. So, you'll be able to host all of the SuperRepo and deploy it through first class integrations in the platform.  
[07:18] But, let's say your team already has a GitHub setup with your own CircleCI, and you're opinionated about that,  
[07:23] you'll also be able to do SuperRepo  
[07:25] in there, and then publish to the platform, and still leverage everything else that comes with it.  
[07:30] And then the last bit here is  
[07:33] this deployment through Marketplace. We don't believe there's a pro code a good pro code developer experience without a good pro code DevOps experience.  
[07:42] And so, we don't want you to be able to build a SuperRepo and then have to go and click UI's to do this.  
[07:47] So, what you'll be able to do is using just a foundry deploy command
[07:50] um whether you run that on your local machine or run that in CI, uh you'll be able to deploy to as many stacks as you want.  
[07:56] Um, your application.  
[07:59] Does that sound exciting?  
[08:02] Do you want to see a quick demo?  
[08:04] All right. I'll jump to my laptop.  
[08:07] Okay.  
[08:08] So, this is a notional demo of an incident triage um tool that I built for my team.  
[08:15] Um it's a very simple one. You'll see that we have a bunch of tickets here, um and if you've been on call at some point,  
[08:21] you probably know that you get a bunch of dumps of stack traces and messages  
[08:26] um in those tickets, and you have some metadata that's not filled, because who has a lot of time for that?  
[08:31] Um and so what we're—what I built here is like build a quick agent that  
[08:36] um I'm going to trigger here. What it does is it looks at this ticket. Um it's an agent that runs in platform, and then it's going to analyze a bunch of information,  
[08:44] call tool calls uh that gets me my on-call schedules, et cetera, who's responsible for that part of the stack,  
[08:51] um and it's going to just triage it to, it's going to decide a severity. It decided who the on-call person based on what they work on,  
[08:58] and then um just like kind of like from the stack trace triaged that.  
[09:01] Um,  
[09:02] and so all of that is built in a SuperRepo. You can actually see the code here from the front-end to the ontology to the back-end that underpins it.  
[09:10] Um, it's all defined in this SuperRepo.  
[09:13] Now, th- this is kind of like the front-end view of this, but I wanted to show you the guts of it.  
[09:18] Um so, what does my ontology look like behind this? Um so, if I pull back the curtain on my on my application,  
[09:24] I have this view which is kind of like my backdoor or admin view of what my ontology looks like.  
[09:30] And you can see that I have two concepts in my world. So, I have the engineer and the incident, and they're linked by an assignment link  
[09:37] between those two objects.  
[09:38] Um, but if you notice those tickets,  
[09:41] so if I like  
[09:42] pull this back,  
[09:43] if you'll notice, I have the service  
[09:45] uh field that's not being filled, and my agent doesn't know about how to triage my my tickets to my services.  
[09:51] And that's because I don't have the concept of a service within my world.  
[09:56] Um, my ontology does not know about services, and that's what we're going to implement very quickly.  
[09:59] Um, so if I go back to my code, I have this `ontology.mts` file  
[10:03] that defines my ontology in code. I can do this programmatically. I can do this in a loop. I can do this with an agent, uh whatever uh you'd prefer.  
[10:11] And what I'm going to do is come here and like,  
[10:14] um and just  
[10:17] uncomment the service object.  
[10:18] Um, and so what I should be able to see is, if I go back to my ontology, kind of like admin view,  
[10:24] it will automatically update. Um and so what it's doing is, it's not just um reading the code in this case, what it's doing is it's reading the ontology back-end that's running locally and just reflecting that state of the world um in here.  
[10:35] So, I can see very quickly, oh, now I have services.  
[10:38] Um, and we know about services, but they're kind of like disconnected. So, what do I do about that?  
[10:42] Well, I have to add links, of course.  
[10:44] Um, and the way that I do this is I link services to incidents, but I also link services together,  
[10:49] because  
[10:51] uh they're interconnected and they have dependencies. And I just need to go there and define a foreign key on the on the incident object.  
[10:59] Um, and and what we should see is, in a second, what we're doing under the hood is we're entirely regenerating your OSDK.  
[11:06] We're regenerating your OSDK, we're changing the development server, we're changing your um your schema there, and then we're reloading your seed data so that you can quickly test um your code changes, you can quickly test your application live as it's going.  
[11:19] Um, and so I think that's kind of like a neat way of visualizing what all that's happening under the hood of my application. Cool. So, now I have different objects. I have services. They get linked to incidents.  
[11:28] Um, how do I make my agent aware of them?  
[11:32] So, if you've noticed, when I did add the service object and I added the foreign key um on the incident,  
[11:39] I get an error in my editor that

<!-- segment 11:30-15:30 (untrimmed overlap) -->
Here is the verbatim transcript of the specified video segment:

[11:30] **Ramzi Karam:** agent aware of them. So, if you've noticed, when I did add the service object and I added the foreign key, um, on the incident, I get an error in my editor that says the service ID is missing from my triage agent. Um, and so that's a neat way of, um, of showing that because I have all of those concepts within this super-repo, when I make a change, I can tell like my editor and my linter rules can tell me, "Hey, you added the service concept to the triage function, but that you haven't handled this in your agent." Um, and so I need to go there, and I just click here, and it tells me, "Oh, like this is my triage agent." It's also defined in my super-repo, um, and I can do that, um, I can add that kind of like connection between services and agents. Um, so I'm going to be to very quickly just do this. Um, I have a prompt here that's pre-saved, and it tells my agent to assign services based on the root cause and analyzing the stack trace. Um, and then I have a tool called that a tool call that gets my service topology, uh, between the different services. Um, and so what I'm doing here is I used a third-party harness, uh. You can bring any harness you want to build an agent within the super-repo, um, and it will also be will have first-class support for agent SDK and everything that Natasha and everyone else spoke about today. Um, and so very quickly, I'll define those services, and this is the error in question, which is my triage decision was missing the service concept, um, that I added in my ontology, I added in my action, but I never updated my agent to do this. Um, and so if we go there, what I should see now is, um, if I close this, I should be able to take a ticket, let's say, um, and then triage it very quickly. Um, and hopefully my agent should now be aware of services, and it should be able to, um, kind of like show me the service view. Oh. One step that I forgot about is, um So, I don't have any seed data. And I actually forgot about adding seed data to this. Um, if we go back very quickly to my to to this view, you'll notice that I have five objects, three objects, but zero objects for my services. Um, and that's because I never went to my services, uh, MTS, which exists in my ontology seed data folder, um, and I never added those. So, I need those to do tests and integration tests. Uh, but I can just go here and uncomment those as well, um, and the service object. Um, and ideally I should be able to kind of like see a change here that tells me that I have those objects reloaded within my local embedded embedded ontology. Um, and so let's go back and run this again. So, if I triage the log in load uh log in latency ticket, um ideally I should be able to get that correctly triaged to my um to my auth system. Um, so I think I like this like services. What happened? Seems like I made a mistake in my code, uh which happens sometimes. Let's see where I did that. Probably didn't write the service down. Um, Cool. We can We can re-triage this service. Um So again, those mistakes happen um often during the development process. It could be a personal So, Still having a problem with that. Um, but the idea here is Well, we can skip this act. That was the last part of the demo, um and I can show you that it works right in a few minutes, but the idea is that this um this usually kind of like I get this quick feedback, and this quick developer loop across those different stages. Um, so what I did there is um I didn't have to go and add that service object to my ontology manually and then define my function, and then define kind of like the front end for it. Um, I can do this all within the super-repo. And if I notice that there is a mistake, or I notice there's a
[15:20] **Presenter:** ...is my ontology manually, and then define my function, and then define kind of like the front end for it. Um, [15:26] I can do this all within the super repo. If I noticed that there's a mistake, or I noticed there's a link missing, [15:31] um I'll go debug this in a second, but I can just do that quick development. Or I can ask my local um coding agents. [15:37] And what I like about this is, I get to spin up 20 worktrees for example, and explore different ideas in parallel, [15:43] and they don't conflict with each other because they're all running locally against a local embedded ontology. Um, and then I get to merge all this together. [15:49] Um, so if you go back to the slide, [15:56] all right, so [15:58] that whole application stack available to you in a super repo. Um, and you'll be able to get access to this at this DevCon. [16:05] Those are the concepts that are available today. Pipelines are not yet available, but they're coming in the future. [16:11] Um, and then most importantly, they get you get to leverage the entirety of the stack, rather than just one component of it. [16:17] Um, so, very quickly, [16:19] um agent definitions, um you can you get to do that today with third party harnesses, an agent SDK is coming soon. [16:25] Um, we've focused heavily on TypeScript function editing, but Python is also in the works, and it's coming very soon. [16:31] Um, then you'll be also able to define automates. And we think automates is particularly important for anyone here who's doing [16:37] um like automatic workflows within your enterprise. [16:40] Um, you'll be able to do that entirely um with agents and automates and objects together within your super repo. [16:46] And then longer term again, as I said earlier, you should be thinking about this as your as kind of like our devic strategy, so you'll get more [16:52] coverage over time. Um, and this is one of the This gets me to my last thing here, [16:57] um which is, we started this super repo idea and like built conviction for it by talking to developers [17:03] at a previous DevCon. Um, and so, [17:07] it's really important, when you come, grab grab us, talk to us. We have three canary sessions running. The entire super repo team [17:13] um is here at this DevCon, so just grab us, tell us what you like about it, what you hate about it. [17:17] Um, and hopefully we will work on fixing and adding those features. [17:21] Um, so, thank you everyone.
