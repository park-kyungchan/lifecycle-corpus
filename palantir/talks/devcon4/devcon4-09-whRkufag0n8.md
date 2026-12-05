---
event: devcon4
index: 9
video_id: whRkufag0n8
title: "Product Launch: Workflow Builder | DevCon 4"
url: https://www.youtube.com/watch?v=whRkufag0n8
duration: 15:26
session_type: product-launch
speakers:
  - name: Helen Qi
    role: Product Manager
  - name: Rahul Hegde
    role: Software Engineer
products: [Workflow Builder, Workflow Lineage, Foundry, Workshop, Automate, Ontology, Pipeline Builder, Code Repositories]
organizations: []
summary: Helen Qi and Rahul Hegde introduce Workflow Builder, a pre-launch Foundry application that turns Ontology objects, actions, functions and LLM steps into a single workflow graph with built-in preview and testing. Helen first explains how Workflow Lineage grew out of the difficulty of managing complex multi-application workflows, covering downstream property usage, permissions, bulk updates and AI usage tracking. Rahul then demos building an outage-alert workflow that determines severity with an LLM, writes it back to the Ontology and texts the on-call employee. He closes with an enterprise example of four connected workflows with live observability and announces three canary sessions.
keywords: [workflow builder, workflow lineage, ontology, automate, foundry, llm, outage alert, preview mode, observability, bulk update, permissions, canary sessions, workshop]
source: palantir/raw/talks/devcon4/devcon4-09-whRkufag0n8.md
corrections: 4
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Workflow Builder | DevCon 4

## TL;DR
- Workflow Lineage is a Foundry application that shows the underlying resources and connections of a workflow, created because users struggled to see what is connected to what.
- Workflow Lineage offers a side panel for downstream property usages, a permissions view that shows every resource as any user, bulk update and delete for actions, Logic and Workshops, and model usage charts for AI and LLM usage.
- Workflow Builder is a new application built on top of the existing backends of Automate, Logic, functions and actions, with the functionality in one page and an end-to-end suite of testing tools.
- In the demo, a new outage alert triggers a workflow that uses an LLM to set a missing severity, writes it back to the Ontology, traverses a link to the assigned employee and texts an LLM-written summary of at most 100 words.
- Workflow Builder supports publishing, a preview mode that shows the exact path an object takes, and live observability of running objects and failures, including a watch list per site.
- Workflow Builder is a pre-launch product with three canary sessions held over the day of the talk and the next day.

## Outline
1. [00:00-00:33] Introductions and the problem of complex workflows
2. [00:33-03:20] Workflow Lineage
   2.1 [00:33-01:06] Origin of Workflow Lineage
   2.2 [01:06-01:43] Downstream usages of object properties
   2.3 [01:43-02:17] Viewing and editing permissions
   2.4 [02:17-02:43] Bulk update functionality
   2.5 [02:43-03:20] Tracking AI and LLM usage
3. [03:20-04:32] Building an outage workflow today and introducing Workflow Builder
4. [04:32-05:40] Demo context: the outage dashboard
5. [05:40-09:05] Building a simple outage workflow
6. [09:05-10:57] Publishing and testing the workflow
7. [10:57-14:19] Enterprise example: four connected workflows
8. [14:19-15:26] Testing in production, canary sessions and closing

## Transcript
### [00:00-00:33] Introductions and the problem of complex workflows

[00:00] **Helen Qi:** Hi, I'm Helen. I'm a product manager at—

[00:05] **Rahul Hegde:** Hi, I'm Rahul. I'm a software engineer at Palantir.

[00:09] **Helen Qi:** So, over a year ago, we realized something in the field. People were building increasingly complex workflows, but managing them became more and more—. You had to go through multiple applications, make sure everything was wired up correctly, and if you change something in one application, you needed to make sure this didn't accidentally affect something later on in your workflow. People were building powerful things, but management was a challenge.

### [00:33-01:06] Origin of Workflow Lineage

[00:33] **Helen Qi:** So, our initial instinct was actually to see if we could make workflow building easier for users. Maybe these workflows didn't need to span across all these applications or be this complex. But as we talked to more and more users, we kept hearing the same thing. Users were asking, "How do I see what's going on in my existing workflows and what's connected to what?" And this is how Workflow Lineage came about. So Workflow Lineage is an application in Foundry that gives you clear visibility into all of the underlying resources and connections to your workflows.

### [01:06-01:43] Downstream usages of object properties

[01:06] **Helen Qi:** So this has brought a lot of value to the field already and I'll jump through a few examples that you guys might already be familiar with. So a lot of production workflows have very powerful objects backing them and these objects have a lot of properties. So to make it easy to have you guys see all of the downstream usages and also see which of those usages actually edits those properties, we have a side panel in Workflow Lineage so that you can see this all in one page. So the next time you're debating whether you need to delete a property, come to this page to make sure that you're not accidentally deleting something else further down in your workstream or affecting something negatively here.

### [01:43-02:17] Viewing and editing permissions

[01:43] **Helen Qi:** Now, let's say you've built out your workflow and it's successful for your team and now you want to extend it to a different team or across your organization. Workflow Lineage makes it easy to see permissions and edit permissions all in one page. So here you can actually see every resource as any user on your platform. And because of the two-way linkage between the graph of resources and the application, you can actually see the exact button or widget that's affected by someone not having permissions to a specific action.

### [02:17-02:43] Bulk update functionality

[02:17] **Helen Qi:** And for all my builders in the room, we know it takes time to continuously upgrade and enhance your existing workflows. So we have a suite of bulk update functionalities that you can use to save you guys time. So if you need to bulk update function-backed actions, Logic, Workshops, or you need to bulk delete actions for a cleanup or migration, you can do this all in one go in Workflow Lineage.

### [02:43-03:20] Tracking AI and LLM usage

[02:43] **Helen Qi:** And finally, if you need to track your AI and LLM usage for your workflows, and you want to answer questions like where even is the AI in my workflow? Is my AI usage going up? Am I hitting token rate limits? You can answer all of this using Workflow Lineage as well with our model usage charts and our model usage coloring legend. So even just with those few features that I've highlighted, Workflow Lineage has clearly made a lot of users' lives easier in the field already with existing workflows. But what about our initial problem of how do we make workflow building easier for users?

### [03:20-04:32] Building an outage workflow today and introducing Workflow Builder

[03:20] **Helen Qi:** Let's take a quick example. Let's say I want to notify someone when an outage alert with high priority comes in. So in plain English, this is pretty straightforward. When an outage alert comes in, see if it's high priority, and if it is, then notify the user. But in Foundry, this can seem pretty complicated to set up. If you're new to the platform, you have to know to define the outage alert object first, write a function to determine the severity, wrap that in an action, create another action for the notification, and after all that, you need to create the original automation trigger to actually start this whole workflow. So there are a lot of apps that you have to jump through and you have to make sure everything is connected correctly. So to help you guys with that challenge, we're introducing a new app called Workflow Builder. So Workflow Builder is a new application built on top of the existing backends of Automate, Logic, functions and actions, but you get all of this functionality in one page as well as an end-to-end suite of testing tools. And so to give you guys a sneak peek and live demo of this right now, I'll be handing it off to Rahul.

### [04:32-05:40] Demo context: the outage dashboard

[04:32] **Rahul Hegde:** Thanks, Helen. All right. So, before we get into building, I'd love to give some context on what we're about to build. Let's say we represent a power supply company and we use this dashboard to track our outages and even take actions like modifying severity or resolving an outage alert. Now, there is a lot happening in this Workshop. So, I'll press Command-I and we'll enter Workflow Lineage. Workflow Lineage gives us all of the objects, links, and actions that are powering the data of this—. And one thing I notice here is that there are a lot of actions. There's a lot of manual work that our employees have to do. So they enter our dashboard, they track new outages, and when they see a new high severity outage, they have to do steps like texting out to an on-call responsible for the outage. That takes a lot of time away from solving the outages and spends a lot of time on the triaging steps. And we should maybe automate these processes so that we can get away from the triaging and spend more time on what matters.

### [05:40-09:05] Building a simple outage workflow

[05:40] **Rahul Hegde:** So we could use Automate to help us automate these tasks, but I'd love to show you how Workflow Builder helps you build quickly and efficiently. So let's jump into Workflow Builder. What I want to build today is a simple flow that lets us take in an outage alert that kicks off a process. We'll determine the severity of the outage and we'll at the end text the on-call provider that I mentioned earlier. This is just going to be one simple case, but as you'll see soon, we'll jump into the real complicated bits after this. So, let's get started. What I need to do now is I need to start from an outage alert. So, we'll grab our outage alert, and that'll kick off the process to get things working. Once I have our outage, we'll determine the severity of the outage. I need to see if the outage is null, and if the severity is null, then we should run an LLM to determine what the outage will be. So, I'm using an inline LLM here, but if you have existing Logic functions with prompts that are already existing, then you can plug those in as well. And we'll have our LLM give us a severity. We'll say give us a medium, high, or low severity. Now, this is a pretty simple prompt so far, but as I mentioned earlier, you'll get into the more complicated prompts and the bits when we go into our enterprise example. Oops, sorry. All right. So, now our LLM is determining the severity for us and we can move on to actually getting that severity back onto our object. One thing that is really powerful about Workflow Builder is that we're backed by all of the objects and actions in the Ontology. So you can persist that data and make sure it exists even outside of this exact view. Okay, so let's just recap what we built so far. We've taken an outage alert which kicks off a process. If our severity is null, we want an LLM to determine the severity for us. And we'll put that severity back on the object for later use. So, this is looking good so far. And I want to actually send that text out. What I'll need is an LLM to summarize the text for me. So, we'll say summarize for text, and, you know, max 100 words so that we don't overwhelm the on—. Sweet. And then once our LLM has that information, we'll again edit the Ontology to add that back on to the—. And now we can send that text. So let's send a text out. And I'll send it—oops, sorry. I'll send it to—we'll have the LLM as our text. And we don't have a number yet. And so that's important as well. Now I know that our outage is linked to an employee. So I can actually traverse the link from the outage to the employee. We support using any Code Repositories function. So you can write code to do this yourself. But we also support Logic and Pipeline Builder style transforms and expressions. So here I can even use an object search around—and we can traverse from outage alert to our employee here.

### [09:05-10:57] Publishing and testing the workflow

[09:05] **Rahul Hegde:** Sweet. So now we have our employee and we can even have that number in there to text out to the employee that we—. Great. So in just a few minutes I've built out a fully functional workflow. I can even publish this and test it out as well. If we go back to our Workshop earlier, I can create an outage alert and we can walk through how it affects the system. So here I'll create an outage alert and we'll say that the severity is—we'll just remove the severity because we know our workflow will determine that for us. I've prefilled the description for us as well and we'll assign it to me so I can get a text at the end. I'll submit this once it's submitted. You can go back to our workflow and I'll walk you through what's about to happen. So our outage will kick off this workflow now. We'll determine that severity again. We'll use an LLM to get that severity for us. And afterwards, we'll have a compute that traverses the link, gets us that employee. We'll then use an LLM to determine the text to send and then we'll send that text in the end. And you can even see that it's running right now from that outage I created in the Workshop here. So, it's currently running the published workflow. And we can even go further. And while I'm building, I can even see what would happen. So I can go into preview mode and I can select an outage and we can actually see it flow through our system and, you know, it goes through and we can see the exact path it took and exactly what's happening at this exact moment. So in this preview I can see that we got a medium severity alert and it's talking about a database outage in New York. Now I did assign it to myself. So, if we check my text right now, it does look like I have a global outage and it looks like it's, you know, affecting New York. So, I don't know if you can—I can show the text, but it's probably for everyone to see.

### [10:57-14:19] Enterprise example: four connected workflows

[10:57] **Rahul Hegde:** I'll go into a more interesting example soon, but it does work and that's great. So, this is just one simple case though. And what about what an enterprise might actually build? We can switch over to that as well. Okay. So, there's a lot happening here. This is four connected workflows and they are working together to build out something similar to what our Workshop was doing manually before. So, I'll explain a bit of what's happening. We have our first workflow that takes on-site reports. These are reports that are happening on site. Our employees are currently building infrastructure and we need to understand exactly what's happening every moment it happens. So we take these reports and we triage them. We check for delays or shortages or even outages and we're able to, depending on the triaging step, take a set of actions. For outages we are going to take that description, determine what the outage actually is, and then create our outage alert. And that kicks off our second workflow. Now, here we have an outage alert that kicks off and it does something fairly similar to what we just built. We determine the severity. We text out that on-call, but it also does a bit more. We're also deploying a survey craft on the scene, so we understand exactly what's happening. We're determining what to send to customers. There's an outage, so we want to make sure that we're notifying the affected customers as well. And so, we have a lot of interesting bits happening here. Now, what's really powerful is that all of these different workflows access different parts of the platform. So, here we have our text and email flow that accesses our notification integrations. So, we can send out that text or even emails for medium or low severity very easily. And when we get new high severity outage alerts, we're using our Ontology's roles and team structures to auto-assign tasks and owners for the outage. Even when we're triaging these on-site reports, we're making sure our operations and compliance are up to date and centralized within Foundry. So, there's no need to juggle multiple systems. Everything's all in one place. Now, there is a bit going on here. And as we keep expanding our enterprise, it'll keep growing. So we want to make sure that there is a good way to understand the observability of your severity outages and I can track how those are currently operating in our system live. I can even track failures. I can see what has failed so far and determine how to fix it. And if you are expanding your enterprise, we even support creating new categories. So here, let's say we're expanding past New York into London. We can create a new watch list and here we can say London. And we can even track how those objects are flowing through our system. We can say what's the site? It's London here. So if I save this, I can now track that there's five new outages.

### [14:19-15:26] Testing in production, canary sessions and closing

[14:19] **Rahul Hegde:** And as I keep building and changing my workflow, I can see how that affects the watch list here and how easy it is to test while you—. We also saw that you can even in production track what the objects and, you know, data is flowing through the system and make sure that everything is working. There's, you know, testing your failures and edge cases, and while we're still a pre-launch product we're very excited to hear feedback from all of you. So we're hosting two canary—three, sorry, three canary sessions over today and tomorrow and we'd love to see you there. So you can see how Workflow Builder isn't just about building one-off automations. It's connecting the core building blocks of the platform to drive real end-to-end change. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Time since the field problem was recognized | Over a year ago | 00:09 |
| What Workflow Lineage is | An application in Foundry giving visibility into all underlying resources and connections of a workflow | 00:33 |
| Workflow Lineage bulk operations | Bulk update function-backed actions, Logic and Workshops; bulk delete actions | 02:17 |
| AI usage questions answered by Workflow Lineage | Where the AI is, whether usage is going up, whether token rate limits are hit | 02:43 |
| Workflow Builder backends | Built on the existing backends of Automate, Logic, functions and actions | 03:58 |
| Demo text summary limit | Max 100 words | 07:50 |
| Demo preview result | Medium severity alert, database outage in New York | 10:20 |
| Enterprise example size | Four connected workflows | 11:22 |
| New watch list for London | Five new outages tracked | 14:19 |
| Product status | Pre-launch | 14:58 |
| Canary sessions | Three, held over the day of the talk and the next day | 14:58 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:05 | Palunteer | Palantir | high | Company name misrecognized; speaker works at Palantir |
| 06:20 | run an LM to determine | run an LLM to determine | high | Acronym misrecognized; the speaker refers to an inline LLM in the same passage |
| 08:32 | we'll have the LM as our text | we'll have the LLM as our text | high | Acronym misrecognized; the LLM summarizes the text in the previous step |
| 09:44 | use an LM to determine the text | use an LLM to determine the text | high | Acronym misrecognized; same LLM text-summary step as above |
