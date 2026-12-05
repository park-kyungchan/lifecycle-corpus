---
event: devcon4
index: 6
video_id: QMKRMEuCoaU
title: "Product Launch: AIP Agents and Ontology-MCP | DevCon 4"
url: https://www.youtube.com/watch?v=QMKRMEuCoaU
duration: "16:22 (last timestamp of the transcript)"
session_type: product-launch
speakers:
  - name: Natasha Armbrust
    role: Group Lead, Agents Team
  - name: Eran Witkon
    role: PM, OSDK and MCP Team
products: [Palantir, Foundry, AIP, AIP Agent Studio, Ontology, OSDK, Dev Console, Workshop, MCP]
organizations: []
summary: Natasha Armbrust and Eran Witkon introduce how to build Ontology-backed AI agents both inside Palantir with AIP Agent Studio and across external applications and third-party frameworks using Ontology-MCP (OMCP). Armbrust demonstrates building a no-code project-tracking agent in AIP Agent Studio that parses meeting transcripts to update Ontology objects and reports, then embeds that same agent into an external OSDK application via Palantir Platform APIs. Witkon launches MCP support for the Ontology in Dev Console, exposing Ontology objects and actions as standardized read/write MCP tools. He demonstrates connecting Ontology-MCP to Microsoft Copilot Studio inside Word, as well as pro-code integrations across Anthropic SDK, OpenAI SDK, and Microsoft Agent Framework using OAuth and OSDK permission controls.
keywords: [aip agent studio, ontology, ontology-mcp, omcp, mcp, osdk, dev console, workshop, agents, microsoft copilot studio, anthropic sdk, openai sdk, oauth]
source: palantir/raw/talks/devcon4/devcon4-06-QMKRMEuCoaU.md
corrections: 2
transcript_source: gemini-video
writer_model: gemini-4-hydrogen
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: AIP Agents and Ontology-MCP | DevCon 4

## TL;DR
- Palantir enables Ontology-backed agents both inside the platform via AIP Agent Studio and outside the platform via Platform APIs, OSDK, and Ontology-MCP (OMCP).
- AIP Agent Studio (launched at DevCon 2) provides a model-agnostic, no-code builder with Ontology-first tools and built-in CI/CD, versioning, deployment, tracing, logging, and evaluations.
- Agents built in AIP Agent Studio can be embedded into any external or existing enterprise application using documented Platform APIs (creating sessions, streaming, and fetching traces) and OSDK.
- Dev Console now turns any OSDK application's Ontology objects and actions into a standardized Model Context Protocol (MCP) server with read and write capabilities.
- Ontology-MCP works with low-code tools like Microsoft Copilot Studio across Office applications (Word, Excel, PowerPoint, Teams) and pro-code frameworks like Anthropic SDK, OpenAI SDK, and Microsoft Agent Framework, using OAuth and OSDK service-user or end-user permissions.

## Outline
1. [00:00-01:21] Introduction and Agenda
2. [01:21-03:27] AIP Agent Studio and the Ontology Foundation
3. [03:27-07:45] Demo: Building an AIP Agent in AIP Agent Studio
   3.1 [03:27-04:29] Project Tracking Use Case
   3.2 [04:29-06:55] Agent Configuration, Ontology Tools, and Production Readiness
   3.3 [06:55-07:45] Live Agent Execution and Updates
4. [07:45-09:53] Demo: Deploying Agents in External Apps via Platform APIs and OSDK
5. [09:53-11:12] Introducing Ontology-MCP in Dev Console
6. [11:12-13:53] Demo: Ontology-MCP in Microsoft Copilot Studio and Word
7. [13:53-16:22] Pro-Code Frameworks, Security, and Closing
   7.1 [13:53-14:47] Pro-Code Frameworks and OAuth Integration
   7.2 [14:47-16:22] Multi-Framework Demo, Security Model, and Closing

## Transcript

### [00:00-01:21] Introduction and Agenda

[00:00] **Natasha Armbrust:** Great. Hello everyone. We're super excited to be here today. We're going to talk about building ontology-connected agents with AIP Agent Studio and Ontology-MCP. My name's Natasha, I'm a group lead here at Palantir on our agents team.

[00:16] **Eran Witkon:** My name is Eran Witkon, I'm a PM in the OSDK and MCP team.

[00:22] **Natasha Armbrust:** So, quick poll of the crowd: who thinks Palantir does agents?

[00:30] **Eran Witkon:** Only the Palantir side.

[00:32] **Natasha Armbrust:** Yeah. So, that's good. That's why we're here today to convince all of you that we are enabling agents both within the Palantir platform and outside of the Palantir platform, all backed by the power of the Ontology. So, what we're going to do in this presentation is we're going to actually build up this entire diagram that you see here. We're going to build an AIP Agent Studio agent that allows you to rapidly prototype and build within Palantir. We're going to take that agent, we're going to deploy it into a third-party application—maybe it's an existing application in your enterprise—and then we're going to show you that you can use any agentic framework that you want that's on the market today with OMCP as the way you can bring your Ontology to those agents. Cool. I'm excited.

### [01:21-03:27] AIP Agent Studio and the Ontology Foundation

[01:21] **Natasha Armbrust:** Back at DevCon 2, we launched AIP Agent Studio. AIP Agent Studio is Palantir's agent builder in the platform. It allows you to rapidly prototype, it allows you to build your agents where your Ontology is, and it also allows you to take those agents to production. But since then, a lot of agent frameworks have come to the market: you've got Anthropic SDK, you've got Vercel, Microsoft Copilot—kind of name your framework—and we want you to leverage the Ontology in all of those agents that you're building.

[01:55] **Natasha Armbrust:** So what we're going to do is actually take the same Ontology and we're going to deploy it with multiple different types of agents. The Ontology we're going to be working with today is very simplified for the purpose of this demo. We're just going to be creating a project tracking system, so we're going to be working with projects, each project has tasks associated with it and those are assigned to people, and then we have reports that we write on projects every week that say the status of the project. So, very simplified for the purpose of this demo. And why is it crucial that the Ontology is actually the backing system for all of your AI agents, whether they're in Palantir or outside of Palantir? Well, the Ontology is your data, your actions, and your logic. It's the verbs and nouns that make up your business. I feel like I don't need to tell you guys, that's why you're here, but the Ontology is a crucial aspect to building both workflows that humans can operate on and AI. So in this case, our actions that we have are basic CRUD operations on our object types: maybe we can update a task, create files, create projects. We also have logic to calculate the cost of a project. And you can imagine that if we were to actually deploy this simple example in practice, it would start to explode in complexity. So our Ontology would have sprints, epics, teams, groups, lots of things, and all of the semantic meaning for how each of these entities relate would be stored in our Ontology.

### [03:27-04:29] Project Tracking Use Case

[03:27] **Natasha Armbrust:** So the first demo we're going to show you today is actually building an AI agent in AIP Agent Studio on top of this, and this is the base foundation that allows both AI and the humans in your business to operate on top of. Cool. So let's actually jump into the demo to build out our AIP Agent. So what are we going to have our agent do? Well, we've got a project tracking system. Let's say I'm just a project manager and what we have is an all-hands that happens every Monday where we get an AI-generated transcript—this is coming from Zoom or Teams, let's say—and what we need to do is take that transcript and actually update our project system so it reflects the latest state of the world. So here I've got our project tracking system, and before AI, before agents, maybe I'd come in here, I'd add a project, add a task, edit certain projects and tasks based off of the transcript. Pretty repetitive, pretty tedious. This is actually something that would be really good for AI to help us with. So I've already built out an agent in AIP Agent Studio that does this, and I'm just going to kick it off while we go under the hood.

### [04:29-06:55] Agent Configuration, Ontology Tools, and Production Readiness

[04:29] **Natasha Armbrust:** So I'm going to bring in the transcript, you can see it here, that I just showed. This is from the all-hands meeting, it's an hour-long meeting, and we're going to see that our agent is going to start to query the Ontology. It's going to look for those projects, those tasks and files, see what the current state is, and it has all of the actions that I would have in this Workshop dashboard, but the agent can now do them. So it can delete task, create task, it can query the Ontology. And that's the power of building within the Palantir platform with AIP Agents and in AIP Agent Studio: you can build your agents where your data is, and so the Ontology is a first-class actor in this system. AIP Agent Studio is model-agnostic, so you can pick your model, and for this task I've created a detailed system prompt here where I say, "Okay, I'm going to give you a transcript and I want you to query the Ontology, I want you to create tasks and projects, look if there's any existing ones and update them if not." And I can do this all in this no-code builder for my agent. And then I have the ability to add first-class Ontology tools into this agent, so I can query the objects with SQL, I can add actions. So AIP Agent Studio allows you to rapidly prototype, it allows the humans in your enterprise that are closest to the domain knowledge to actually build the agents—you don't need to be a developer in order to create agents—it has an Ontology-first toolset. But the other thing that I do want to emphasize—and we'll talk more about this in the deep-dive session we have later for AIP Agent Studio—is that it allows you to take a prototype workflow and deploy it into production. So an agent that maybe takes less than 34 lines of code—actually Eran will show some of the code later to build agents that you can use for these third-party applications—well, you can deploy these agents into production very easily because AIP Agent Studio will manage the complexity—I like to call it the complexity iceberg—of what's under the hood. So if you actually want to manage CI/CD pipelines, versioning, deployment, tracing, logging, evaluations, all of that comes out of the box for AIP Agent Studio.

### [06:55-07:45] Live Agent Execution and Updates

[06:55] **Natasha Armbrust:** So let's jump back over to this agent and let's see what it's been doing. So it's created a bunch of tasks for us, and we can see that these tasks have actually been edited in real time. So I'll look at Sarah C's scheduled a meeting with the customer. Let me look at the transcript and actually see where that happened, so we can see that it's actually updating here in real time. Okay, this is non-renderable font, but if I show it in this screen, we can see: "Okay, let's add a new action item: I had a meeting with Customer Success about the dashboard requirements." So our Project Portal's updating as we get in new information on our tasks and the agent's working. Okay. And then we're creating reports on each file.

### [07:45-09:53] Demo: Deploying Agents in External Apps via Platform APIs and OSDK

[07:45] **Natasha Armbrust:** So if we go back to the slides and our diagram that we're building up here, we created an agent in Palantir, but you're not restricted to just using that agent within Palantir. You can get all the benefits from AIP Agent Studio, but using your agent in any third-party application or service. And you can do this through our Platform APIs and our OSDK integration. So if we go back to the demo... Okay, so this is an OSDK app. I built an OSDK, but you could just use any existing app in your enterprise; it doesn't need to be built within Foundry. But let me open this app up. Okay, so I've got my meeting reports. I've got the same UI, actually, but it's much more native to maybe what I'm used to using as a project manager—maybe this is where I come every week—and so I would love to just be able to use that same agent that we built out before in this application. So I'm going to upload the next week's all-hands and we can see it start to spin here. We can see the handoff that it's doing, its reasoning process, and this is all powered through our Platform APIs. You can create sessions, get the trace of a session, continue the stream—all documented publicly—and we'll actually be doing this and we'll walk through building a third-party application, a React app, with AIP Agent Studio in our deep-dive session, so please join us there to learn more about how to do this. We can see the agent spinning and it's starting to update our projects and tasks. Okay, cool. If we go back to the diagram again. Okay, we built an agent in Palantir, we allow you to deploy it anywhere that you have an existing application or service, but we also know there are many agent frameworks out there today and we want you to bring the power of the Ontology into any agent that you're building. And so I'm going to pass it to Eran to talk about Ontology-MCP.

### [09:53-11:12] Introducing Ontology-MCP in Dev Console

[09:53] **Eran Witkon:** Thank you, Natasha. Hi everyone. With a show of hands, who was here—not here—in Palo Alto on DevCon 1? Great. So happy to see you back. On DevCon 1, one of the things we introduced was the OSDK, which is basically the ability to take the Ontology or the power of the Ontology and connect it to any application that you're building, whether that's in TypeScript, Python, Java, or we even have people writing applications in Go. What we're now showing here on this screen is a very simple Ontology with actions of this same project management application with the same objects and actions that the Dev Console is giving you. And what we're introducing now is the MCP for the Ontology. So with this, when I enable this, this Dev Console application would become an MCP server that would be available for any MCP client to consume. And if you don't know what MCP is all about, MCP stands for Model Context Protocol, which is the industry standard for how agents would talk to any tool provider through a standardized protocol.

### [11:12-13:53] Demo: Ontology-MCP in Microsoft Copilot Studio and Word

[11:12] **Eran Witkon:** So the second show of hands is: who's using Office applications? Good, much more people than the ones that attended DevCon 1. Wouldn't you want to take all the power of the Ontology and bring it into your Office application? So let's see if that works here. What I did is I've used Microsoft Copilot Studio, which is a low-code agent-building application, and I've created an agent called Palantir PMO Assistant. And as you can see here, I've created in the tools section an MCP connection to our Ontology. And that MCP connection in the Ontology is going to list here the tools. These are the same resources that we saw in our Dev Console application: every action becomes a tool, the objects are available, everything is available in the MCP server. If we now go into my Word, and I need to create a monthly project report on whatever I'm doing in my projects. Let's use this Copilot agent, ask it to list all of my projects. And now if we're not going to get rate-limited or just timed out, it's actually going to retrieve the information from the Ontology and bring it here into my Word environment. And whatever I'm showing you here in the Word environment could be done in your Excel if you want to get the numbers of your projects, it could be done in PowerPoint to generate your project presentation, or what have you. And we're seeing the data coming back here. And, with a click, "Add to document," voila, I'm done. So I've just integrated the data from my Ontology into my application. And just to show you a super crazy thing, I can even say "delete my projects." And it's actually going to delete the projects on my Ontology because this is not just a read interface, it's a read and write interface. And if you're giving the permissions to the users to do these operations, it will actually delete the projects, and if I now query them again, I won't get anything back.

### [13:53-14:47] Pro-Code Frameworks and OAuth Integration

[13:53] **Eran Witkon:** So let's go back here and see that we've now used this Copilot Studio integration and we're giving you detailed description on how to connect to this Copilot framework, but we're also supporting any third-party pro-code environment or framework. This is Anthropic SDK, this is OpenAI SDK, this is Microsoft Agent Framework, or what have you. And the integration is very simple because it's based on the industry standard, the MCP standard. And what you can see here, we're creating an OAuth client and getting the token, and we're passing that token to the agent, and the agent can connect to the Ontology and do the operations.

### [14:47-16:22] Multi-Framework Demo, Security Model, and Closing

[14:47] **Eran Witkon:** Last thing that I want to show you here is that we built this mini client that takes all of these three frameworks: Anthropic with its own model, Microsoft with GPT-4o, and OpenAI with GPT-4o mini, and we'll tell the agents to connect. Now all of these agents are connecting through the MCP protocol to the Ontology, and we can tell it, "Hey, take the transcript that Natasha just showed us and run the demo," and we will soon see that they're thinking. This one is starting to use the tools, the other two are still thinking, and eventually they're going to come back with the same updates to the Ontology. They're now analyzing the transcript and updating the Ontology. Because this is integrated, as I showed you before, to Microsoft framework, that would actually run as part of your Teams meeting because it's integrated into Teams. Last thing about security here: basically the same principles that apply to any OSDK application. You can use either a service user that has the same permissions for all users, or the end user's permission, so you have the same controls over what the agent can do as you have with a standard OSDK application. And I'll hand it to you for some finishing notes.

[16:22] **Natasha Armbrust:** Great. Let's go back to the slides because Eran just deleted all my data, so I can't demo anymore. Cool, great. So we showed today that you can build agents everywhere, both inside the Palantir platform and outside in Workshop applications or existing applications, using AIP Agent Studio's agent loop or any third-party agent framework. All these agents have one thing in common: they are backed by the Ontology. It's your data, your actions, and your logic that create that semantically meaningful layer for AI to operate on. We have deep-dive sessions and a Canary Workshop, so join us for both of those and you can learn more about building with OMCP or with AIP Agent Studio. Thank you so much. Your agents should use the Ontology and connect them to your organizations. Thank you.

## Key facts
| Fact | Value | Time |
| --- | --- | --- |
| AIP Agent Studio initial launch | DevCon 2 | [01:21] |
| Demo Ontology domain | Simplified project tracking system (projects, tasks, people, weekly reports; CRUD actions and project cost logic) | [01:55] |
| Meeting transcript length used in demo | 1-hour all-hands meeting | [04:29] |
| Code size cited for third-party agent comparison | Less than 34 lines of code | [04:29] |
| OSDK initial launch | DevCon 1 (Palo Alto) | [09:53] |
| OSDK languages mentioned | TypeScript, Python, Java, Go | [09:53] |
| Ontology-MCP (OMCP) launch | Dev Console option exposing Ontology objects and actions as a read/write MCP server | [09:53], [11:12] |
| Low-code integration demonstrated | Microsoft Copilot Studio ("Palantir PMO Assistant") in Word; applicable to Excel, PowerPoint, and Teams | [11:12], [14:47] |
| Pro-code frameworks & models demonstrated | Anthropic SDK (Anthropic model), Microsoft Agent Framework (GPT-4o), OpenAI SDK (GPT-4o mini) | [13:53], [14:47] |
| Authentication and permission model for OMCP | OAuth client token; service user or end-user permissions (same as OSDK) | [13:53], [14:47] |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
| --- | --- | --- | --- | --- |
| [00:00] | Agent Studio | AIP Agent Studio | high | Canonical product name (also at [00:32], [01:21], [03:27], [04:29], [07:45], [16:22]) |
| [09:53] | Developer Console | Dev Console | high | Canonical product name |
