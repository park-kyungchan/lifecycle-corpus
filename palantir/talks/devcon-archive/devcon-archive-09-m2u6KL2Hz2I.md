---
event: devcon-archive
index: 9
video_id: m2u6KL2Hz2I
title: "Product Launch: Managing Production Applications with Workflow Builder"
url: https://www.youtube.com/watch?v=m2u6KL2Hz2I
duration: 18:56
session_type: product-launch
speakers:
  - name: Unknown speaker 1
  - name: Cameron
  - name: Yousef
    role: Forward deployed engineer at Palantir
products: [Workflow Builder, Workshop, AIP, Foundry, Ontology]
organizations: [Palantir]
summary: Cameron introduces Workflow Builder, a split-screen view that maps a Workshop app to the Ontology resources (objects, actions, functions, logic, LLMs) behind it. He demos provenance down to property and widget level, out-of-date function version upgrades, Ontology permission and submission-criteria checks, and usage metrics for migrations. Yousef, a forward deployed engineer, uses it on a customer service engine to debug a Black Friday refund workflow, approve three upgrade proposals and check a user's permissions. The roadmap covers deeper provenance, upgrade and refactor tooling, creating workflows from scratch and moving workflows from manual to assisted to automated.
keywords: [workflow builder, workshop, ontology, provenance, function upgrades, permissions, submission criteria, usage metrics, migrations, aip, llm, customer service engine, debugging, forward deployed]
source: palantir/raw/talks/devcon-archive/devcon-archive-09-m2u6KL2Hz2I.md
corrections: 29
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Managing Production Applications with Workflow Builder

## TL;DR
- Workflow Builder opens from a Workshop app with Command-I and shows a split-screen view of the app beside the graph of Ontology resources (objects, actions, functions, logic, LLMs) that power it.
- Clicking through the Workshop app highlights the backing resources; the demo traces an AI-generated summary to a logic function and GPT-4o mini.
- It shows provenance down to property level on object types and variable and widget level in Workshop.
- An out-of-date functions coloring lists current and target versions and lets users with permission kick off upgrade proposals.
- Ontology permission views show view, edit and run access per resource and highlight actions with identical submission criteria; application views and action metrics show usage for migrations.
- Yousef used it on a customer service engine to find and approve three action upgrade proposals and check a user's permissions.

## Outline
1. [00:00-00:38] Introduction to the Workflow Builder launch
2. [00:38-02:32] Why Workflow Builder: understanding, maintaining and building workflows
3. [02:32-05:04] Demo: split-screen view of a Workshop app and its Ontology resources
4. [05:04-13:09] Problems Workflow Builder addresses
   4.1 [05:04-06:57] Provenance at property and widget level
   4.2 [06:57-09:26] Function version upgrades
   4.3 [09:26-11:17] Ontology permissions and submission criteria
   4.4 [11:17-13:09] Usage metrics and migrations
5. [13:09-17:36] Field demo in a customer service engine
   5.1 [13:09-16:20] Inspecting the customer service engine
   5.2 [16:20-17:36] Fixing out-of-date actions and checking permissions
6. [17:36-18:17] Field demo wrap-up
7. [18:17-18:56] Roadmap

## Transcript

### [00:00-00:38] Introduction to the Workflow Builder launch

[00:00] **Unknown speaker 1:** Welcome back. Hearing a lot of good hacking going on upstairs, very exciting. Welcome back to another set of product launches. I'm really excited about this one. I think, as you're seeing, the complexity of what you can build is really limited by how much complexity you can understand, or really how much complexity your tools help you understand. This next product launch is the X-ray, CT, MRI that will help you dig into what's actually going on under the hood. So very excited to show you guys that, and it also has my new favorite keyboard shortcut in the platform. So with that, I'll give it to K Yousef [?] to show you more.

### [00:38-02:32] Why Workflow Builder: understanding, maintaining and building workflows

[00:38] **Cameron:** In February we took a look at a lot of workflows that customers and business teams have been building with AIP, and we saw all these cool and powerful things that people have been building. And while it was very easy to see the actual Workshop app and/or the OC [?] app on top of the workflow, it was very difficult to understand what was all the wiring underneath the hood. So what were my objects, what are the actions, what are the functions powering the workflow, and how do they all connect together? And so we decided we need to build a first-class view to help build that understanding. The idea behind this, we had three different goals. The first: to help that top-level understanding at a high level. Where's my AI in the workflow? What Ontology resources am I using? But also fine-grained questions like what models am I using, what versions, how do functions tie in, is it pro code, is it low code, what external systems am I connected to, am I computing on build in the pipeline or on demand in logic? And compared to many products, AIP in Foundry does take all of this provenance very seriously, but even then you have to slowly work through all the different products to really build out that mental map. And the reverse is true: how often have you worked on a project that you want to hand off, only to have to spend hours and hours building content or writing documentation, and then as soon as there's a significant change, you know, it's all become a little meaningless? The second goal: maintaining workflows. It's important for maintenance as well. When you're keeping track of a workflow, how much it's being used, debugging it when it's got problems, setting permissions correctly, all of these tasks take a very precise view of how the workflow has been built. And building, let's say I have to wire up a new part of the workflow that has an elaborate action connected to a function connected to a model, we hold a lot of state in our head, which is difficult or sometimes impossible to communicate to others. But this is something we face day to day as builders. So I want to jump into a demo now and show you where we got to so far with this.

### [02:32-05:04] Demo: split-screen view of a Workshop app and its Ontology resources

[02:32] **Cameron:** So this is a pretty simple Workshop application, an outage alerts inbox. We've got some alerts at the top here, and then an AI-generated summary. But if I press Command-I, it will open up Workflow Builder, where you'll be taken to this kind of split-screen view where you've got the Workshop app on the right-hand side and the graph of Ontology resources that power it on the left. This sort of mirrors the slide I had up at the start, where you've got a kind of separation between how it looks on the right-hand side, the workflow itself, and then the wiring under the hood of the car. An analogy is a bit like a car, where many people know how to drive, everyone knows how to drive, but you guys are the builders, the developers, the mechanics actually building and wiring it together under the hood. So you can see here there's a bunch of objects, functions here at the bottom, actions, logic at the top backed by different LLM models, LLMs, and the Workshop application. And as I click through the Workshop app, you can see highlighting on the left the resources that are powering that piece. So over here, when I click on the table, you can see the outage alert object is glowing in blue. As I click on these buttons, you can see those actions in the middle there glowing in blue. And as I click this AI-generated summary, you can see that's powered by this logic function and in turn by GPT-4o mini. So even after just a few seconds in here, we get a sense of what LLMs are powering it, what functions, what actions, and we could dive into each of these to understand a bit further. If we want to expand out from these, we can click on any of the nodes to see how many actions, which other actions depend on this object type, or functions, or Workshop applications, and the same for any nodes. You can kind of grow that web endlessly to see what else you're connected to.

[04:26] **Cameron:** But let's take a look at a more complicated Workshop application. So this is the supply chain control tower. Under the hood this is actually tons of object types, different Workshop applications, a lot of complexity, but you can't really tell that here. You could go into Workshop edit mode and comb through, but it'll take a while to kind of work your way through and build that map. So again, if we press Command-I, we'll hop over to the split-screen view of Workflow Builder. We'll have the Ontology resources on the left and the Workshop app on the right. Similar graph to what we had before, just a lot more nodes, a lot more object types on the left here. And once again, as I click through the application, you can see highlighting the different resources that power these different widgets I'm on. So once again these object types, functions, actions, logic, LLMs, Workshop apps, sort of laid out very similarly, showing us all of the pieces that feed into the app.

### [05:04-06:57] Provenance at property and widget level

[05:04] **Cameron:** Now I want to go through three or four different problems that we've seen people run into that we think this can really help with. So the first is around provenance. When you're building really complicated workflows, you're going to constantly run into the question of: if I make this change, what is this going to affect elsewhere? If I delete this property from this object type, what will that affect? What do I have to go and update? You run into that all the time in real workflows. So at a top level on the graph itself, you can see this object type over here, manufacturing plant. We can already see the web of things that it connects to. We can expand out to all these other link types and so on. At the object type level you get that across the graph, of course. But going a layer deeper here, I can see a list of properties when I pull open the details panel, and I can see provenance at the very property level. So I can see the plant name is used in an action, a function and all these Workshop apps. I can see country key using a bunch of different Workshop apps. So really this gives me that very deep granularity, where if I was to change the schema, or remove or edit one of these properties, I know exactly what functions I need to go and update, what actions, and so on. Really helping me both feel secure that I've rolled out the changes correctly and I'm not going to break something, and also just helping me find those things in the first place. And then for provenance on the other end, at the Workshop application, if we go back to our split-screen view, we have this entities panel at the bottom here where I can pull up the different entities that are feeding into the Workshop application. So if we look at the delivery object type down here, we can see all of the variables and widgets that feed off this object type. So again, very granular provenance right down to the variable and widget level. Like here you can see impact 3 [?] variable in Workshop is referencing delivery status and from ID properties of the delivery object type. So on both ends of the spectrum, we're really trying to give you the most granular provenance so you can understand exactly where you need to go ahead and update.

### [06:57-09:26] Function version upgrades

[06:57] **Cameron:** Another problem that we see and we hear about all the time is around upgrading functions. So you can see I've got several functions over here. If you've used functions, you'll know when you publish a new change, you'll get a new tag for them. So here we've got version 1.0.0 3.5 7.1.1 [?], and that's great because you can reference those different versions, try out a later version while you're building confidence it works, it does what you want, while still being secure that the old versions are there. But something that people run into in practice when they're building workflows is that they just have to spend a lot of time managing and making sure that they've rolled out the upgrades correctly, and that could be a bit of a time sink, a bit of a pain. So back on zooming out to the graph, we can swap over to the out-of-date functions coloring, and you can see here immediately at a glance across our entire workflow these different nodes which are using outdated versions, all these red nodes down here. And then we can grab and select a few of these. Like I'll grab these actions down here, pull up this panel, and we'll get a list at the bottom here, a table view of the different actions and the current version and the target version. So you can see here a bunch in 4.2, 5.1, the latest is 7.1.1, which we want to upgrade to, and I can kick off a proposal to do so if I have permissions. So again, that's helping you speed up your rollout of function versions. On the flip side, kind of separate to Workflow Builder, the other thing that we're working on is letting consumers kind of pick ranges of versions, so you're not pinned to a specific version. You can say, I'll take all patch upgrades, or all patch and minor versions, and that kind of just reduces the number of upgrades you need to do in the first place. But I see these two features as kind of going hand in hand to help reduce upgrades while still giving you stability and assurance that you're rolling out changes as you need to. So that's function upgrades.

[08:48] **Unknown speaker 1:** So if you're, say, managing a bunch of different lambdas, across, or some other function, serverless code in a classic cloud, you'd have to go and see, okay, where are these things actually used, how do I actually manage different versions across them, how do I go and upgrade them. Whereas now you have a unified view to be able to go in and say, okay, I can actually see holistically how this is being used across a workflow, and across maybe even several workflows here.

[08:48] **Cameron:** Exactly, yeah. And you can build on the several workflows point. You can build this graph as you want, for it to cover all the functions, the Workshops, everything you care about, almost as your monitoring dashboard as you're building your workflow, whether it's all within here or SDK apps externally as well.

### [09:26-11:17] Ontology permissions and submission criteria

[09:26] **Cameron:** Sweet. So another thing I want to show is around permissions. Another thing people run into all the time when they're managing workflows that span different teams and organizations is making sure permissions are set correctly across the board. So I can swap over to the Ontology permissions tab, and we can take a look at, across the board, you can see I've got a mix of view and edit access to whether I can change the definition of these things. And then when we swap to data and execution, you can see what I have permission to actually run. So a lot of these actions I actually can't run myself. And that's very helpful at a glance if you're trying to debug why a particular user does or doesn't have access. You can see across the whole board, across all these different resource types, and then correct that if you need to. And then on the objects themselves, something that we've heard a lot about is the same kind of problem for submission criteria. So let's say you want several actions to have the exact same submission criteria. That means the users or user groups that can submit it, execute the action. You can highlight matching actions over here, and across the graph it will highlight actions that have the exact same submission criteria. So here you can see there are two. If you expect there to be more, again that's giving you a debugging tool to help correct the permission setup.

[10:40] **Unknown speaker 1:** So there's a zoomed-out view, permissions, and the very zoomed-in one for actions. So that's, if I say, just to get my v0 [?] working, go in, edit things, maybe add an individual user or a group temporarily, here's where I can go in and say, okay, this was fine maybe for prototyping, but as I roll out to production I now get that visibility without needing to say, where did I accidentally misconfigure an IAM role or add a random user to a bucket or something.

[10:40] **Cameron:** Yeah, and you can see that here back on the first workflow that I showed, which was a kind of dummy one that I've tested. I run into this problem myself, where I've set it to myself, as I expect to be able to run the workflow, and it's actually not set up correctly. Three of these nodes are correct, they let me submit it, but two of them don't. So it would help me debug that kind of problem where I've just been prototyping quickly, now I want to roll it out and actually get the correct group set up there.

### [11:17-13:09] Usage metrics and migrations

[11:17] **Cameron:** Last feature, or kind of problem statement, is around usage. So often, when you're coming in, like when we were coming in and looking at all these new workflows, you want to understand from a bird's-eye view what's actually useful, where are people using things in the platform. And at a glance, the fastest and easiest way to do that is by looking at the applications themselves. So here, with the application views coloring, you can see this Workshop on the right-hand side, 724 views in the past four weeks. Without knowing anything, that's telling me there's something going on here. I could throw 50 more Workshops on here, we could take a look at where the usage is happening. These ones on the left, they don't have many views directly, they're embedded Workshops, so maybe that's expected, but it kind of tells you where the action's happening, where all the people are going into this application down the end here. And then similarly on actions, if you pull up the action metrics tab at the bottom for an action, you can see this action, without knowing anything, we know people have been running this for a year, it's been succeeding, heavily used. That tells us something about the workflow. And then other actions we'll see there's no metrics for this one, or some of them will have sparse usage. Very useful with migrations as well. We've had a lot of people that have built out new V2 actions, they want to move over gradually, and then they're checking, are the V1 actions still getting usage after I've migrated over? Oh yeah, they are. I better check out where that's still being used. Let me expand the graph. Kind of a migration story, using the metrics as well. Cool. That's kind of a speedrun through the product. I'm now going to hand over to Yousef [?], who is going to show us how it's being used in the field today.

### [13:09-16:20] Field demo: inspecting the customer service engine

[13:09] **Yousef:** Yeah, cheers, Cameron. So hi everyone, my name is Yousef. I'm forward deployed here at Palantir. That means I build these workflows, so I build the objects, the links, the actions to do this. But it also means I understand the opportunity to push to full automation happens after you've built that initial workflow. So you kind of understand the problem a bit more, you have this opportunity to push to more automation, but you don't have the benefit of a blank Workshop. You're going to need to start with someone else's Workshop or a previous Workshop. So we've seen this a lot in the customer service engine, where developers create their own data, logic and actions to basically respond to customers, but they always have to update their Workshops because the customers us [?] don't stay the same. Various new products come up, new processes come up, and they're always maintaining, enabling, extending those actions. So let's take an example of this, the customer service engine. This is a Workshop, and someone's basically raised a flag saying, hey, the return order update is broken and it's not working as expected. So if I move here in my Workshop and I scroll to the bottom here, I can see I have an order return panel, and there's some information here about Black Friday and a valid return, and I just want to inspect that a bit further. Well, I press Command-I, and it will generate my Workflow Builder dynamic Al [?]. And this is literally everything everywhere all at once in one place. So here is the exact same Workshop I had, and if I look at the entities that are backing it, I can then scroll down to the same place, navigate to the panel, and then look a bit deeper here into what is actually the components going into this. So something that immediately catches my eye is this suggested action object. So I can see this is backing a couple of things, parameters, but I want to actually see what it is. So if I go to my objects and pick up the suggested action object, I can see that it's powered by two logic functions. This is how we dynamically generate suggested actions, using the kind of agents. And then if I go into order request, which is the kind of issue we want to see, I can see that that's backed by a function called refund days. And if I look at that a bit further, into that function, I can see not only does it helpfully show me the actual code that is used to back that action, but there's a super helpful AI-generated description here, basically giving me an overview of what's going on. And again, this is all in one place. I haven't left Workflow Builder. What immediately draws my eye is this calculate refund days. It's a function that's being used to calculate refund days based on a Black Friday offer, and I'm just slightly curious if someone's done that properly. I want to see where that's coming from. Again, if I drill down, I can see it's coming from an Ontology object called product catalog. Seems all right. I can jump in here and see it's got a Boolean called Black Friday offer, and just to double-check, I can see yes, it's being used in the right function and it's being used in the Workshop. So I'm pretty happy that this is all okay, and that's helped me understand this workflow a lot better.

### [16:20-17:36] Field demo: fixing out-of-date actions and checking permissions

[16:20] **Yousef:** But as Cameron showed, we don't need to individually inspect everything to surface these issues. So the next thing I want to do is look at, okay, why isn't this thing working well? Here I can use one of these kind of helpful categorizations. I can jump into the out-of-date usages. I can immediately see everything that's going on here. I'm going to have a problem somewhere around here. So if I jump in here, look at the invoice update, I can see that this has an outstanding upgrade. So what's happened here is someone's upgrade the function to better right back to the RP object [?], maybe there was some kind of upgrade, but I actually haven't passed that through to the action. So I can do that easily, but I don't want to do that one. I can see that these are also out of date, so I can select multiple, and I can approve an upgrade of these three actions, and that's going to generate three proposals to fix this. There it is. So I'm pretty happy now, fixed the kind of out-of-date issues. The last thing I want to check, just before I go back to the user and say it's fixed, is if they have the right Ontology permissions. So I'm going to pick the user that gives me the most trouble with permissions, Cameron. We get in, and surprise, surprise,

### [17:36-18:17] Field demo wrap-up

[17:36] **Yousef:** he's missing some permissions issues. So there I'm going to make sure that I check that he's in the right groups, correct groups, and should have permission for that, and then finally go back and tell it it's fixed. So that's how we use Workflow Builder in the customer service engine, how I've been using it recently. I think I'd get on board, all of our best developers are using this to understand, build, extend their workflows. And yeah, really looking forward to see what you guys do with it.

[17:36] **Cameron:** Sweet, thank you, Yousef. So, looking forward a little, we really want to keep going on the... actually, can we swap back to the slides from the demo? I think... actually, yeah, sorry. So I think, looking forward,

### [18:17-18:56] Roadmap

[18:17] **Cameron:** we're primarily looking to deepen the understand, maintain and build tooling that we have today to solve the initial problem statement of giving you a better understanding of your workflow tooling to manage and upgrade it. So this includes deeper provenance, things like I kind of showed you on the object and the Workshop end, upgrading and refactor functionality, and also some tools for creating your workflows from scratch in the first place. And in the AI context, we're also thinking about how we can help move workflows up the AI curve from fully manual to assisted to eventually automated, and the kind of tooling that would complement that beyond just Workshop applications and caps [?] that we saw there, but also automations and other monitoring tools on top.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Keyboard shortcut to open Workflow Builder from a Workshop app | Command-I | 02:32 |
| Model behind the AI-generated summary in the outage alerts demo | GPT-4o mini | 03:49 |
| Workshop views shown in the usage demo | 724 views in the past four weeks | 11:56 |
| Action usage example | Run for a year, succeeding, heavily used | 12:32 |
| Actions with identical submission criteria in the demo | Two | 10:03 |
| Nodes the presenter can submit vs cannot in the first workflow | Three can, two cannot | 11:17 |
| Latest function version in the upgrade demo | 7.1.1 | 08:11 |
| Upgrade proposals generated in the field demo | Three | 16:57 |
| Planned feature | Consumers pick ranges of function versions (all patch, or patch and minor) | 08:11 |
| Planned feature | Deeper provenance, upgrade and refactor tooling, creating workflows from scratch, moving workflows from manual to assisted to automated | 18:17 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:38 | K Yousef | K Yousef [?] | low | Name unclear; left as heard and marked |
| 00:38 | OC app | OC [?] app | low | Term unclear; left as heard and marked |
| 01:16, 01:54, 05:04, 05:42, 06:57, 18:17 | Provence | provenance | high | Data provenance is the topic; ASR homophone |
| 06:19 | prevalence | provenance | high | Same topic as surrounding provenance sentences |
| 01:16 | proc code | pro code | high | Contrast with "low code" |
| 03:10, 03:49 | LM models / LMS | LLM models / LLMs | high | Acronym misheard |
| 03:49 | GPD 40 mini | GPT-4o mini | high | Model name misheard |
| 03:49 | click on any of the no | click on any of the nodes | medium | Graph nodes discussed; word cut off |
| 04:26 | noes | nodes | high | Graph nodes |
| 04:26 | comeb through | comb through | high | ASR error |
| 02:32, 04:26 | command I / command ey | Command-I | high | Keyboard shortcut named in the intro |
| 04:26 | the work app on the right | the Workshop app on the right | medium | Parallel sentence earlier refers to the Workshop app on the right |
| 06:57 | impact 3 variable | impact 3 [?] variable | low | Variable name unclear; left as heard and marked |
| 06:57 | version 1.0.0 3.5 7.1.1 | version 1.0.0 3.5 7.1.1 [?] | low | Version numbers unclear; not guessed |
| 07:34 | Time sync | time sink | high | Idiom "a bit of a time sink" |
| 07:34 | out ofd functions / outdate versions | out-of-date functions / outdated versions | high | Feature named later as out-of-date usages |
| 08:11 | work Builder | Workflow Builder | medium | Product name in context |
| 10:40 | vzero | v0 [?] | low | Likely "v0" prototype; marked |
| 10:40 | IM am rooll | IAM role | high | Cloud permissions term |
| 11:56 | toab | tab | high | ASR error |
| 12:32 | you who who | Yousef [?] | low | Handoff; next speaker introduces himself as Yousef; marked |
| 13:09 | palente | Palantir | high | Company name; "forward deployed" at Palantir |
| 13:47 | customers us | customers us [?] | low | Unclear phrase; left as heard and marked |
| 14:27 | dynamic Al | dynamic Al [?] | low | Unclear phrase; left as heard and marked |
| 15:06 | RP object | RP [?] object | low | Unclear name; left as heard and marked |
| 16:20 | cam Conor | Cameron | medium | Speaker referred to by first name elsewhere |
| 16:20, 16:57 | out ofate usages / out of dat issues | out-of-date usages / issues | high | ASR error |
| 17:36 | youf | Yousef | high | Speaker name |
| 18:17 | andd caps | and caps [?] | low | Unclear term; left as heard and marked |
