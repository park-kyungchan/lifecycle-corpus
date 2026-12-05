---
event: devcon6
index: 7
video_id: mZcpr3vX_XY
title: "Code in Prod: Scenario Agents x HD Hyundai Oilbank for Blending Disruptions | DevCon 6"
url: https://www.youtube.com/watch?v=mZcpr3vX_XY
duration: 12:06
session_type: code-in-prod
speakers:
  - name: Simon
    role: Works on the Ontology
  - name: Jinho Kim
    role: HD Hyundai Oilbank; about 10 years at the company, 5 years using Palantir Foundry
products: [Foundry, Ontology, Scenarios, Workshop]
organizations: [HD Hyundai Oilbank, Palantir]
summary: HD Hyundai Oilbank describes its Product Scheduling System (PSS), built on the Ontology, for refinery blending and shipping schedules. Frequent disruptions such as delayed vessels force costly manual replanning of hundreds of cells in Excel-like workflows. Palantir presents a rebuilt Scenarios feature, now a first-class Ontology primitive, in which an agent drafts, validates and cost-optimizes schedules in a sandbox before a human merges them to production. The session ends by announcing that scenario agents have shipped to everyone.
keywords: [scenarios, scenario agents, hd hyundai oilbank, refinery scheduling, blending, ontology, sandbox, gantt chart, what-if analysis, validation logic, cost optimization, merge, human review]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-07-mZcpr3vX_XY.md
corrections: 8
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Code in Prod: Scenario Agents x HD Hyundai Oilbank for Blending Disruptions | DevCon 6

## TL;DR
- HD Hyundai Oilbank runs one of the largest refineries in South Korea, processing about 450 k-barrels of crude per day with over 2,500 shipping schedules and over 2,300 blending schedules per year.
- Its Product Scheduling System (PSS) is built on the Ontology and replaced Excel-based planning.
- One gasoline batch involves over a hundred cells, and changing one schedule forces changes to all following schedules because they share intermediate inventories.
- A scenario is a lightweight sandbox on the Ontology; the rebuilt Scenarios feature is launched as a first-class Ontology primitive, available immediately with actions, functions, applications and agents.
- In the demo, a scenario agent regenerates a full cost-optimized schedule set after a vessel delay, re-making pucks until validation logic passes, and a human merges the result.
- Scenario agents were announced as shipped to everyone.

## Outline
1. [00:00-00:27] Introduction
2. [00:27-04:55] HD Hyundai Oilbank's scheduling challenge
   2.1 [00:33-01:09] Company scale
   2.2 [01:09-02:03] PSS and gasoline blending
   2.3 [02:03-03:01] Value chain and the need for what-if studies
   2.4 [03:01-04:51] Gantt chart walkthrough and pain points
3. [04:55-06:46] Scenarios as an Ontology primitive
4. [06:46-10:04] Demo: scenario agent after a vessel delay
   4.1 [06:46-07:47] Scenario agent concept
   4.2 [07:47-09:23] Running the agent
   4.3 [09:23-10:04] Comparison report and merge
5. [10:04-12:06] Recap and what is next

## Transcript

### [00:00-00:27] Introduction
[00:00] **Simon:** All right, hey everyone. I'm Simon. I work on the Ontology.

[00:04] **Jinho Kim:** Hi, I'm Jinho Kim from HD Hyundai Oilbank.

[00:08] **Simon:** Today, as the previous speaker just said, we want to show you how we're using agents on Scenarios. A scenario is a safe sandbox on the Ontology, and we're using it to provide the agent with an environment it can operate in.

### [00:27-04:55] HD Hyundai Oilbank's scheduling challenge
[00:27] **Simon:** Now, Jinho, can you tell us a bit more about what challenges we are facing every day in the oil industry?

[00:33] **Jinho Kim:** Sure. Let me explain about my company. HD Hyundai Oilbank runs one of the largest refineries in South Korea. Every day, we process about 450 k-barrels of crude, and every year we run over 2,500 shipping schedules and over 2,300 blending schedules. So scheduling is not a small task for us. I would say it's the heartbeat of the plant. About me, I've been here for 10 years and I've used Palantir Foundry for the last five.

[01:04] **Jinho Kim:** Today we'll talk about the core system of our company, the Product Scheduling System, which we call PSS. Let's take gasoline as an example. Every day, we blend thousands of kiloliters of it, and we mix different components such as reformate, alkylate and different kinds of naphtha. The blending ratio must be exact to fulfill the requirements of the gasoline spec. This work was quite complex because data was scattered everywhere and our planning was done in Excel before we met Palantir Foundry. There were a lot of inefficiencies. So we built PSS on top of the Ontology to connect everything in one place, faster and simpler.

[01:49] **Jinho Kim:** A refinery never stops changing, and that's why we also needed the scenario feature to handle frequent replanning. Since we ontologized all data, this enables us to use scenario features easily.

[02:03] **Jinho Kim:** Let me walk you through our value chain. This is the picture to keep in mind. First, crude oil comes in, and in the process unit we treat it: we remove the sulfur or we reform it. This makes semi-products, and these semi-products go to the buffer tanks. Then we follow the schedule, and each intermediate goes directly into a final product, such as gasoline, diesel or jet fuel.

[02:32] **Jinho Kim:** Here's the key point: a refinery runs 24/7, so it almost never stops, and this whole chain never stops either. This means when one thing changes upstream or downstream, for example we are running out of crude oil or a ship is late, we must fix the schedule right away. Every time this happens, we need to run what-if studies. For years, we did it all in Excel files, but the work doesn't stay as data, it's hard to manage, and it's hard to reuse. In the last six months, we turned it into a real system, so let me show you.

[03:06] **Jinho Kim:** This is the image of it. At the top of the Gantt chart, you will see the purple pucks. Each one represents a vessel schedule. Below that, the rows break down into two types of operations: white for production and dark purple for confirmed vessel loading by each tank. The system lets schedulers build a full schedule to meet those vessel schedules.

[03:31] **Jinho Kim:** This is our real scheduling Gantt chart. First, I'll make a puck, one white block, which means we're going to produce one batch of the gasoline product. The puck has been made. Then we're going to go inside, so that we can see the blending module. Here, we built a gasoline recipe cell by cell. When I click a cell, I can see the trend right away on the right-side panel. If I click the quantity, I can see the tank inventory of the [?]

[04:06] **Jinho Kim:** But one batch is still over a hundred cells, which means if I want to make one batch of gasoline, I have to modify 100 cells. And one schedule is never enough. That's the worst part. If I modify only one schedule, all the following schedules must be modified because we are sharing the same intermediate inventories. This kind of job is really time-consuming, and being done by a human, it may carry a risk of making mistakes.

[04:36] **Jinho Kim:** Our question was, what if we could run these studies in a safe, virtual space, one that never touches our real data? And what if an AI agent could help? That's what we built, a scenario agent on top of Foundry's scenario feature. To show how scenarios make it possible, I'll pass it to Simon.

### [04:55-06:46] Scenarios as an Ontology primitive
[04:55] **Simon:** Exactly. If we want to use an agent to create schedules, we don't want that agent to operate directly on the production data. Instead, we want the ability to create many different schedule proposals. It requires a lot of trial and error, and that's why we need a sandbox. This is where Scenarios come in. A scenario is a lightweight sandbox on top of the Ontology. Using these scenarios, we can spin up multiple of them and then run agents to try and create different schedules.

[05:29] **Simon:** As some of you might know, Foundry has had a product called Scenarios for several years. But that product was embedded somewhere in Workshop, it was quite hidden away and not very easy to use, and it was focused on modeling use cases. We thought that the idea of running agents in this sandbox environment is really exciting. That's why we took this product, completely rebuilt it, and we are now launching it as a first-class primitive in the Ontology.

[06:02] **Simon:** Once you create a scenario, you're able to use it immediately. It's available for the entire Ontology, and there's no need to wait for any kind of indexing. It instantly allows you to use all the tools that you're used to from your main Ontology. You can run actions on the scenario, you can run functions, you can run all the applications that you already have, and you can run an agent on the scenario. Inside that scenario, the agent can operate as if it were directly editing the live data, but it's not yet editing the live data. It's just in the sandbox.

[06:39] **Simon:** Jinho, can you now show us how you are using these agents to create better schedules inside of a scenario?

### [06:46-10:04] Demo: scenario agent after a vessel delay
[06:46] **Jinho Kim:** Sure. Like I said before, the refinery faces many unexpected circumstances. Maybe a semi-product runs short, or a vessel schedule gets delayed for weather issues. To handle these situations, we built a scenario feature, and on top of that, the scenario agent automatically drafts a schedule and presents it to the scheduler. Before this, schedulers had to work through dozens of these case studies. Now the agent runs them instead, cutting the time dramatically and delivering an optimized result every single run, because we implemented the optimization logic into the scenario agent.

[07:29] **Jinho Kim:** This is an example. What you see here is the optimized schedule set generated by the scenario agent. Now, let's say there was bad weather, so ship number one was delayed. If we swap the vessel schedule, as you can see, we have to recreate a completely new schedule set.

[07:47] **Jinho Kim:** Before the scenario agent existed, when this kind of change happened frequently, we focused only on speed, not on cost efficiency. This was because we were running out of time, so we wanted to get it out ASAP. But now, I'm simply going to create a new scenario object, and I'm going to tell the scenario agent to rerun the whole schedule set. Let's watch it. Now I'm calling the scenario agent, just inputting a title and giving a small prompt, and if I click the submit button, the scenario agent itself is going to make the whole schedule set.

[08:31] **Jinho Kim:** The agent has started. On the right panel, you can see how the agent thinks, and you can see the pucks being created. The interesting thing is that we gave the validation logic to the scenario agent. You can see that the agent keeps deleting and making again and again so that it validates. Finally, you can see a yellowish metric over there. That is an error. If the error comes up, the agent remakes the puck until it fits the validation logic. Every schedule it builds is already cost-optimized, because, like I said, I implemented the cost optimization logic into the scenario agent.

[09:23] **Jinho Kim:** This is the comparison report. Case number one is before we swapped the shipping schedule, and case number two is after we swapped it. All I need to do is check whether case two is right. If I think it's valid, all I have to do is click the merge button over there. A scenario is a really safe sandbox, so it doesn't interfere with the main branch. We can do whatever we want inside the scenario, and if you think it's valid, I can just merge into the main branch. If I click it, the job's done.

### [10:04-12:06] Recap and what is next
[10:04] **Simon:** Amazing. Let's take a step back and look at what we just saw in this demo. First, we had an unexpected delay. One of the ships was late, and that invalidated our complete original schedule. In the past, Jinho and his team would have to crunch a bunch of Excel sheets for many hours under time pressure to try and create a new schedule. The new schedule they came up with probably wouldn't even be optimal, and as a result the company is losing money.

[10:35] **Simon:** Now, as you have seen in this demo, it is incredibly easy to spin up an agent on the scenario to try and create a schedule. The crucial thing is that this agent can use a really tight iteration loop. It can make a change on the scenario to try it out, and then it can run all the tools of the Ontology. It can run functions to evaluate the constraints of the schedule. It can run other functions to calculate costs, and then make further changes if required. Once the agent concludes that the scenario is finished, or that the schedule proposal is good, it passes it on for final human review. Then Jinho can open the review dashboard, look at the changes being proposed, and if he likes them, merge them back into production using the merge button.

[11:25] **Simon:** We've already used scenario agents to transform the operations at HD Hyundai Oilbank, and we have a lot more in the works. We want to use scenarios as a collaboration environment for the different teams. We also want to use that final human decision-making process, approving or not approving a scenario, in order to approve the agentic reasoning. And the good news for all of you today is that we just shipped scenario agents to everyone. Please go and try them out at this DevCon. If you have any questions, come find us afterwards, and we'll be happy to help. Thank you for listening.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Crude processed per day | About 450 k-barrels | 00:41 |
| Shipping schedules per year | Over 2,500 | 00:41 |
| Blending schedules per year | Over 2,300 | 00:41 |
| Jinho Kim tenure | 10 years at company; 5 years on Palantir Foundry | 00:58 |
| System | Product Scheduling System (PSS), built on the Ontology | 01:09 |
| Time to build real system from Excel workflow | Last 6 months | 03:01 |
| Cells per gasoline batch | Over a hundred | 04:06 |
| Scenarios status | Rebuilt and launched as a first-class Ontology primitive; no indexing wait | 05:57 |
| Scenario agents availability | Shipped to everyone | 11:52 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:08 | as Anurag just said | as the previous speaker just said | low | Name of previous speaker is not otherwise supported in this file; neutral wording used |
| 02:59 | Jinhoo / Jin-hu | Jinho | high | Speaker name consistent with introduction |
| 03:56 | tank inventory of the | tank inventory of the [?] | low | Sentence cut off; audio gap until 04:06 |
| 04:06 | Speaker 1 | Jinho Kim | high | Same speaker continues from the Gantt demo |
| 04:55 | Speaker 2 | Simon | high | Same voice as the introduction |
| 10:04 | Philipp Bärfuss | Simon | low | Raw label differs from the earlier name, but the content continues Simon's Scenarios explanation; unresolved whether this is a different presenter |
| 01:16 | kilo liters; reformate, alkylate, naphthas | kiloliters; reformate, alkylate, naphtha | high | Spelling and terminology |
| 01:33 | planning done in Excel / scare- scattered | our planning was done in Excel / scattered | high | Stutter |
