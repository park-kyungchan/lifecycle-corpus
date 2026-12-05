---
event: devcon5
index: 6
video_id: vckWTAbGly4
title: "Product Launch: Developer Experience | DevCon 5"
url: https://www.youtube.com/watch?v=vckWTAbGly4
duration: 8:18
session_type: product-launch
speakers:
  - name: John
products: [Foundry, Ontology Manager, Ontology, Code Repositories, Dev Console, OSDK, Foundry CLI, SuperRepo, Embedded Ontology]
organizations: []
summary: John previews the future of developer experience in Foundry. He first walks through the many UI steps needed today to build a full-stack app (ontology, function back end, Dev Console front end with an Ontology SDK). He then demos a new Foundry CLI that scaffolds the same stack as code in one repo (the "super repo") in about 8 seconds, runs it locally with the Embedded Ontology, and propagates code and ontology changes through the generated SDK into the React app with hot reload.
keywords: [developer experience, foundry cli, super repo, embedded ontology, ontology sdk, dev console, code repositories, typescript, python, react, vite, hot reload, local-first, ontology as code]
source: palantir/raw/talks/devcon5/transcripts/devcon5-06-vckWTAbGly4.md
corrections: 4
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Developer Experience | DevCon 5

## TL;DR
- Today, building a full-stack Foundry app means many UI steps: define object types in Ontology Manager, create a code repository for functions, tag a release, create a Dev Console application, generate an Ontology SDK, and create another repo for the app.
- The new Foundry CLI creates a new repo (internally code-named the super repo) containing ontology definitions, Python and TypeScript functions, and a React and Vite app, in about 8 seconds.
- The Embedded Ontology runs the ontology on the developer's laptop (localhost:8080) with no connection to Foundry required.
- Editing a function or the ontology in code triggers automatic recompilation and SDK regeneration; removing the priority property made the React app flag the missing property immediately.
- The setup is hot-reloadable, lets users choose their own build tooling (this demo used NX) and create their own templates, and is hosted wherever the developer wants.
- The stated goal is a first-class, local-first experience for developers and agents in Foundry.

## Outline
1. [00:00-02:32] Today's workflow for building a full-stack app
   1.1 [00:26-00:58] Create the ontology in Ontology Manager
   1.2 [00:58-01:26] Define the back end as a function in a code repo
   1.3 [01:26-02:07] Create the front end with Dev Console and a generated Ontology SDK
   1.4 [02:07-02:32] Why the many steps exist
2. [02:32-05:09] Demo: the new Foundry CLI and super repo
   2.1 [02:40-03:34] Scaffolding the repo and environment
   2.2 [03:34-04:29] Repo structure, build tooling and templates
   2.3 [04:29-05:09] Running locally with the Embedded Ontology
3. [05:09-07:46] Demo: TaskFlow app and change propagation
   3.1 [05:09-05:59] The TaskFlow app
   3.2 [05:59-06:43] Change 1: modify a function in code
   3.3 [06:43-07:46] Change 2: remove an ontology property
4. [07:46-08:18] Closing

## Transcript

### [00:00-02:32] Today's workflow for building a full-stack app

[00:00] **John:** All right. Hello. My name is John. I'm going to keep this light. Today I'm going to talk to you about the future of developer experience in Foundry. I'm going to give you a sneak peek of what's to come in the coming months. But first, let's ground it in what we can do today. We're going to go through what it would look like to build one of those amazing full-stack apps that we just saw in the many demos before me.

[00:26] **John:** So, let's go through that. The first step is you probably want to start with creating your ontology. To do so, we're probably going to want to go into Ontology Manager. Click the new object type button. From there, start to give it a name, choose where you're going to save it, add some extra metadata, start to define your properties one by one. Once you've done all of that, you click the create button. Once you go through that, you finally have something in the ontology, and you iterate on all your different object types and links so that you can click the save button in your ontology. Once you've gone through that, you probably want to define your back end.

[00:58] **John:** To define your back end in Foundry, that means you need to go create a function. That means you probably want to spin up a new code repo. So, you click that button. From there, you pick what language you want to choose, give it a name, choose where you're going to save it, iterate on your actual logic in VS Code. Once you've done that, you go through the process of tagging a release. Once you give it a version, you click the right button, the tag and release one. When you do so, checks start to run. Once that's through, you finally have a version of your back end that you want to use.

[01:26] **John:** That means we now get to go create our front end. To do that, we need to go spin up a new Dev Console application. So, we click that button. Choose a new name, choose where to store it, what type of application it's going to be, start to generate a new Ontology SDK. That means we need to add all the object types that we created earlier on, and once we go through that, we click the save changes button. Once we do that, we get to generate a new version. That means we need to choose what language we want to generate the SDK in, so that we can finally go and spin up, once the generated SDK, of course, is published, we get to create another repo so that we can define the full-stack app that we set out to build at the very beginning.

[02:09] **John:** Now, that was a lot of clicking, but it's there for a reason. Every single one of those apps has a lot of depth and flexibility and customization built and baked into it. That is not something that we take lightly. It enables users across the technical spectrum in all of your organizations to be impactful and able to operate independently, and that's something that's not going away anytime soon.

### [02:32-05:09] Demo: the new Foundry CLI and super repo

[02:32] **John:** But for developers, is there something else that we could do? That's what we're going to flip to and go through in the demo. I'm just going to show you the new CLI that we've been building and how it all fits together. I'm in my devcon folder. I'm just going to run the Foundry CLI to create a new repo, code-named internally as the super repo. I'm going to call my project devcon-demo. And voilà, in 8 seconds, we have the same set of steps that I just described.

[03:07] **John:** You can see I already have in code, in that same repo, ontology definitions, functions built in both Python and TypeScript, and a full app in React and Vite. I'm going to use whatever tool I'm used to. In this case, I like using Bun. I found it to be very fast. I'm going to set up my environment. As it spins up some stuff, I'm going to walk you through the structure a little bit more. Just to remind you again, we have an ontology, functions, an app. We can look at the ontology definitions. Again, it's all defined in code. You can see we have an object with some action defined. If we go into the functions folder, you can see we have Python and TypeScript functions. And the application is a pretty standard React Vite app.

[03:51] **John:** We go back here, and in this particular setup, we've set it up to use NX. NX is just a simple project [transcript gap] to anything in particular. You get to choose whatever build tooling you prefer. You get to even create your own templates if you have something that makes more sense for your organizations.

[04:16] **John:** We can see the different things that are running. We designed it so that it has hot-reloadable servers, so as you make changes in whatever components of your project, you get to see the outcomes immediately. Those feedback loops have never been tighter. In this case we have the web app that we've created, and voilà! You can clearly tell this was built by a back-end engineer to demonstrate that we have all these features.

[04:39] **John:** I'm going to create a random product, which means the ontology is already running, and this is all running on localhost:8080. Using this new technology that's called the Embedded Ontology, it's running straight on your laptop. No need to connect to Foundry to do any of the things that I just described. We can even run functions, again, right in code. In this case, I'm going to calculate discount in TypeScript and then calculate it again in Python, just to flex that I can do both.

### [05:03-07:46] Demo: TaskFlow app and change propagation

[05:03] **John:** You can already see this is pretty exciting. You have all these things defined in code. I'm going to go through a more complicated app that I have been building for the last few days. It's called TaskFlow, so I'm going to run the same command and spin it up. As that gets started, I'm going to explain what this project is. It's a simple task inbox with a few different tasks that I have across my team.

[05:32] **John:** I can feed in some tasks across my team. Every task has a name, some comp- [?], priority, and you can see this number for every single task. This is what I was experimenting with for the last two days. We realized that medium, low, high is too simple. We decided to implement a custom function that calculates priority based on certain fields in the ontology that matter.

[05:59] **John:** I'm going to walk you through why we think this new way of writing your applications is very exciting, by doing two different changes. If we go to our code, we have this function that I just described, that estimates the task complexity, and we've gotten some feedback saying that they would rather have the estimations from zero to 10. So, we're just going to make a simple change in code, and immediately as I do so, the servers are already picking it up. Everything is recompiling. Once that's through, the SDK gets generated, the app picks it up, and that means if I go back to Foundry, look at my app and refresh, voilà! All the complexities are now calculated from zero to 10, which is exactly the goal that I wanted.

[06:43] **John:** The second version of this that is very exciting is what happens when you make changes to your ontology, and how this propagates across the different components of your app. In this case, again, we have the ontology, we have some task object, an employee object. We've come up with this task complexity metric, which we're very happy about. So, I'm going to get rid of the priority property. We don't need this anymore. And I saved this.

[07:07] **John:** To flip back to my terminal, you'll see that things are already picking up automatically, and the SDK is getting generated, which means I get squiggly lines in my actual React app once the SDK is generated. You'll see that now it will freak out that the priority on the task doesn't actually exist. Once this is through, there we go. It tells you that the priority property doesn't exist anymore, and now I have much more confidence in how I roll out changes to my products as I continue to build all the workflows that I want to capture in code.

### [07:46-08:18] Closing

[07:46] **John:** With that, flip back to slides. To wrap this up, we're building this with the developers front and center. We're so excited to bring this to you, from the flexibility of hosting the code wherever you want, to those tight feedback loops, local first. I think the developers and agents deserve this first-class experience in Foundry, and we're building this with one thing in mind, and that's: developers, developers, developers, developers! Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Time to scaffold the repo with the Foundry CLI | 8 seconds | 03:07 |
| Internal code name of the new repo | super repo (SuperRepo) | 02:50 |
| Demo project name | devcon-demo | 02:54 |
| Languages for functions in the scaffold | Python and TypeScript | 03:12 |
| App stack in the scaffold | React and Vite | 03:16 |
| Package tool used in the demo | Bun | 03:19 |
| Build tooling used in the demo | NX (replaceable; custom templates supported) | 03:51 |
| Local server address | localhost:8080 | 04:39 |
| Embedded Ontology | Runs on the laptop with no Foundry connection | 04:46 |
| TaskFlow change 1 | Task complexity estimate rescaled to 0 to 10 | 05:59 |
| TaskFlow change 2 | priority property removed from the ontology; React app flags it after SDK regeneration | 06:43 |
| Roadmap statement | Sneak peek of what is coming "in the coming months" | 00:06 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 02:50 | the super repo | super repo (SuperRepo) | medium | Canonical product name list uses SuperRepo; spoken as "super repo" |
| 03:51 | NX is just a simple project ... to anything in particular | NX is just a simple project [transcript gap] to anything in particular | medium | Raw text is missing words (ASR gap at 04:07 in raw); marked rather than guessed |
| 05:32 | some comp- like priority | some comp- [?], priority | low | Truncated word (possibly "complexity"); raw wording kept and flagged |
| 07:46 | developers, developers, developers, developers | developers, developers, developers, developers | high | Overlap segment 07:40-08:23 merged with the main transcript; duplicate lines removed |
