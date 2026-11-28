# Code in Prod: Scenario Agents x HD Hyundai Oilbank for Blending Disruptions | DevCon 6

- **Event**: `devcon6` (#7)
- **URL**: https://www.youtube.com/watch?v=mZcpr3vX_XY
- **Duration**: `12:06` (`726`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=4`, `input_tokens=69049`, `output_tokens=4732`)

---

- **[00:00] Simon:** All right, hey everyone. I'm Simon. I work on the ontology.
- **[00:04] Jinho Kim:** Hi, I'm Jinho Kim from HD Hyundai Oilbank.
- **[00:08] Simon:** And today, as Anurag just said, we want to show you how we're using agents on scenarios.
- **[00:15] Simon:** So a scenario is a safe sandbox on the ontology and that scenario we're using in order to provide that agent with an in our with an environment that it can operate in.
- **[00:27] Simon:** And so now, Jinho, can you tell us a bit more about what challenges we are facing every day in the oil industry?
- **[00:33] Jinho Kim:** Sure. So, let me explain about my company.
- **[00:36] Jinho Kim:** So, HD Hyundai Oilbank runs one of the largest refinery in South Korea.
- **[00:41] Jinho Kim:** So everyday, we process about 450 k-barrels of crude and every year, we run over 2,500 shipping schedules and over 2,300 blending schedules.
- **[00:53] Jinho Kim:** So scheduling is not a small task for us. I would say it's the heartbeat of the plant.
- **[00:58] Jinho Kim:** And about me, I've been here for 10 years and I've used Palantir Foundry for the last five.
- **[01:04] Jinho Kim:** So, today we'll talk about the core system of our company.
- **[01:09] Jinho Kim:** The product scheduling system, we call it PSS.
- **[01:13] Jinho Kim:** So let's take gasoline as an example.
- **[01:16] Jinho Kim:** Everyday, we blend thousands of kilo liters of it and we mix different components such as like a reformate, alkylate and any kinds of naphthas.
- **[01:24] Jinho Kim:** And the blending ratio must be exact to fulfill the requirements of the gasoline spec.
- **[01:30] Jinho Kim:** And this work was quite complex because
- **[01:33] Jinho Kim:** data was scare- scattered everywhere and we planning done in Excel before we met Palantir Foundry.
- **[01:40] Jinho Kim:** So there were a lot of in- inefficiencies.
- **[01:43] Jinho Kim:** So we built PSS on the top of the ontology to connect everything in one place,
- **[01:48] Jinho Kim:** faster and simpler.
- **[01:49] Jinho Kim:** And a refinery never stops changing.
- **[01:52] Jinho Kim:** And that's why we also needed the scenario feature to handle frequent replanning.
- **[01:57] Jinho Kim:** Since we ontologized all data,
- **[01:59] Jinho Kim:** so this enables us to scenario features easily.
- **[02:03] Jinho Kim:** So let me walk you through our value chain. So this is the picture to keep in mind.
- **[02:07] Jinho Kim:** So first, crude oil comes in
- **[02:09] Jinho Kim:** and in the process unit, we treat it, such as we remove the sulfur or we reform it.
- **[02:16] Jinho Kim:** So this makes semi-products, and these semi-products goes to the buffer tanks.
- **[02:21] Jinho Kim:** And then we follow the schedule, so each of the intermediate directly goes into final product to become a final product such as gasoline, diesels, or jet fuels.
- **[02:32] Jinho Kim:** So here's the key point:
- **[02:33] Jinho Kim:** a refinery runs 24/7, so it almost never stops.
- **[02:37] Jinho Kim:** So this whole chain never stops either.
- **[02:40] Jinho Kim:** So this means when one thing changed upstreams or the downstreams, for example,
- **[02:44] Jinho Kim:** we are running out of crude oil or the ship is late,
- **[02:47] Jinho Kim:** we must fix the schedule right away.
- **[02:49] Jinho Kim:** So every time this happens, we need to run what-if studies.
- **[02:54] Jinho Kim:** So for years, we did it all in Excel files,
- **[02:56] Jinho Kim:** but the work doesn't stay as data, and it's hard to manage,
- **[02:59] Jinho Kim:** and it's hard to reuse.
- **[03:01] Jinho Kim:** So in the last 6 months, we turned it into a real system, so let me show you.
- **[03:06] Jinho Kim:** So this is the image of it. So at the top of the Gantt chart, you will see the purple pucks.
- **[03:11] Jinho Kim:** Each one represents a vessel schedule.
- **[03:14] Jinho Kim:** And below that, the rows break down into two types of operations:
- **[03:18] Jinho Kim:** the white for the production and the dark purple for confirmed vessel loading by each tanks.
- **[03:25] Jinho Kim:** The system lets schedulers build a full schedule to meet those vessel schedules.
- **[03:31] Jinho Kim:** So this is our real scheduling Gantt chart, so first, I'll make a puck,
- **[03:35] Jinho Kim:** the one block, one white block, and it means
- **[03:38] Jinho Kim:** we're going to produe- produce one batch of the gasoline product.
- **[03:42] Jinho Kim:** So the puck has made.
- **[03:44] Jinho Kim:** And then we're we're going to go inside there, so
- **[03:46] Jinho Kim:** so that we can see the blending module, yeah, there you go.
- **[03:49] Jinho Kim:** So here, we built a gasoline recipe cell by cell.
- **[03:53] Jinho Kim:** So when I click a cell, I can see the trend right away on the right-side panel.
- **[03:56] Jinho Kim:** So if I click the quantity of it, I can see the tank inventory of the
- **[04:06] Speaker 1:** But one batch is still over a hundred cells, so I- which means if I want to make one batch of the gasoline, I have to modify 100 cells.
- **[04:14] Speaker 1:** And, one schedule is never enough. That's the worst part. Because if I just modify only one schedule of it, and all the following schedule should be modified because we are sharing same intermediate inventories.
- **[04:27] Speaker 1:** So,
- **[04:29] Speaker 1:** this kind of job is really time-consuming and done by a human, so may have a risk of to making mistakes.
- **[04:36] Speaker 1:** So, our question was, what if we could run these studies in a safe, virtual space, one that never touches our real data? And what if an AI agent could help?
- **[04:46] Speaker 1:** So, that's what we built, an scenario agent on the top of Foundry's scenario feature.
- **[04:51] Speaker 1:** To show how scenarios make it possible, I'll pass it to Simon.
- **[04:55] Speaker 2:** Exactly. So if we want to use an agent to create schedules, we don't want that agent to operate directly on the production data.
- **[05:04] Speaker 2:** Instead, we want to have the ability to create many different schedule proposals. It requires a lot of trial and error, and that's why we need a sandbox.
- **[05:14] Speaker 2:** And this is where Scenarios come in.
- **[05:16] Speaker 2:** So a scenario is a lightweight sandbox on top of the ontology.
- **[05:22] Speaker 2:** Using these scenarios, we can spin up multiple of them, and then run these agents to try and create different schedules.
- **[05:28] Speaker 2:** And so,
- **[05:29] Speaker 2:** as some of you might know,
- **[05:32] Speaker 2:** Foundry has actually had a product called Scenarios for several years.
- **[05:37] Speaker 2:** But that product was embedded somewhere in Workshop,
- **[05:40] Speaker 2:** it was quite hidden away, and not very easy to use, and it was focused on modeling use cases.
- **[05:46] Speaker 2:** We thought that the idea of running agents in this sandbox environment is really exciting.
- **[05:52] Speaker 2:** And that's why we took this product,
- **[05:55] Speaker 2:** we completely rebuilt it,
- **[05:57] Speaker 2:** and we are now launching it as a first-class primitive in the ontology.
- **[06:02] Speaker 2:** Once you create a scenario,
- **[06:04] Speaker 2:** you're able to use it immediately. It's available for the entire ontology,
- **[06:08] Speaker 2:** and there's no need to wait for any kind of indexing.
- **[06:11] Speaker 2:** It can instantly uh it instantly allows you to use all the tools that you're used to from your main ontology.
- **[06:17] Speaker 2:** You can run actions on the scenario,
- **[06:20] Speaker 2:** you can run functions,
- **[06:21] Speaker 2:** you can run all the applications that you already have,
- **[06:25] Speaker 2:** and you can run an agent on the scenario.
- **[06:27] Speaker 2:** And inside of that scenario,
- **[06:30] Speaker 2:** the agent can operate as if it was directly editing the live data, but it's not yet editing the live data. It's just in the sandbox.
- **[06:39] Speaker 2:** And so, Jin-hu, can you now show us how you are using these agents to create better schedules inside of a scenario?
- **[06:46] Speaker 1:** Sure.
- **[06:47] Speaker 1:** So like I said before, the refinery faces many unexpected circumstances.
- **[06:53] Speaker 1:** Maybe a semi-product run short, or a vessel schedule may get delayed for weather issues.
- **[06:58] Speaker 1:** To handle these situations, we built a scenario feature, and on the top of that, scenario agent automatically drafts a schedule, and presents it to the scheduler.
- **[07:08] Speaker 1:** So before this, schedulers had to do many work
- **[07:12] Speaker 1:** through dozens of this case studies, and now the agent runs them instead, so cutting the time dramatically and developing uh delivering an optimized result every single run, because we implemented the optimizers that optimization logic into the scenario agent.
- **[07:29] Speaker 1:** So this is example of it. So now, what you see here is the optimized schedule set generated by the scenario agent.
- **[07:35] Speaker 1:** Now,
- **[07:36] Speaker 1:** let's say there was a bad weather, so ship number one was delayed. So if we swap the vessel schedule, as you can see,
- **[07:44] Speaker 1:** so we have to recreate a completely new schedule set.
- **[07:47] Speaker 1:** So before the scenario agent existed,
[07:49] when this kind of change happened frequently, we focused only on speed,  
[07:54] not on cost efficiency.  
[07:56] This was because we are running out of time, so we wanted to get it out ASAP.  
[07:59] But now,  
[08:01] I'm just making a simply, to create a new scenario object,  
[08:04] and I'm going to tell a scenario agent to rerun  
[08:08] whole schedule sets. So let's watch it.  
[08:10] So now I'm calling this, uh, scenario agent,  
[08:13] and  
[08:14] just inputting some titles,  
[08:16] and give some  
[08:17] small prompts of it,  
[08:19] and if I click submit button,  
[08:21] the scenario agent itself going to make whole schedule sets.  
[08:31] So, agent has started. So on the right panel, you can see how the agent thinks, and you can see the pucks are, uh, creating.  
[08:41] And the interesting thing is, we just let,  
[08:44] we just gave the validation logic into the scenario agent. So you can see that these agents keep  
[08:49] deleting and making again and again.  
[08:52] So, so that it validates  
[08:55] like, uh, finally. So do you can see, you can see that like a yellowish metric over there? That is an error.  
[09:00] So if the error comes up,  
[09:03] the agent remakes the puck until it fits the validation logic.  
[09:09] So every schedule it builds is already cost-optimized, like I said, I just implemented the cost optimization logic into the scenario agent.  
[09:23] So this is the comparison report. So case number one is before we swapped the shipping schedule, and case number two  
[09:30] is after we swapped the shipping schedule.  
[09:34] So  
[09:36] all I need to do is just check it if it's right on the case two. So if I think it's valid,  
[09:41] all I should do is just click the merge button over there. So scenario is like a really, like a safe sandbox in there.  
[09:47] So it doesn't interfere to the main branch.  
[09:50] So we can do whatever we want inside the scenario, and if you think it's valid, I can just merge into the main branch of it.  
[09:56] So if I click it,  
[09:58] and job's done.  
[10:04] **Philipp Bärfuss:** Amazing.  
[10:06] Let's take a step back  
[10:08] and look at what we just saw in this demo.  
[10:11] So first, we had an unexpected delay.  
[10:14] One of the ships was late,  
[10:16] and that invalidated our complete original schedule.  
[10:18] So in the past,  
[10:20] Jinhoo and his team would have to go and crunch a bunch of ex- Excel sheets  
[10:24] for many hours under time pressure  
[10:27] to try and create a new schedule.  
[10:29] The new schedule that they would come up with probably wouldn't even be optimal, and as a result, the company is losing money.  
[10:35] And now, as you have seen in this demo,  
[10:38] it is incredibly easy to spin up an agent on the scenario  
[10:42] to then try and create a schedule.  
[10:44] The crucial thing here is that this agent can use this really tight iteration loop.  
[10:49] It can make a change on the scenario to try it out,  
[10:53] and then it can run all the tools of the ontology. It can run functions to evaluate the constrains- constraints of the schedule.  
[10:59] It can run other functions to calculate costs,  
[11:02] and then make further changes if so required.  
[11:06] And then,  
[11:07] once the agent concludes that the scenario is finished, or that the schedule proposal is good,  
[11:12] it will pass it on for final human review.  
[11:14] And then Jinhoo can open the review dashboard, look at the changes that are being proposed,  
[11:19] and if you like them,  
[11:21] you can merge them back into production using the merge button.  
[11:25] Um,  
[11:27] so this scenario agents, we've already used them to transform the operations  
[11:31] at Hyundai Oilbank,  
[11:33] and we have a lot more in the works.  
[11:34] We want to use them there  
[11:36] in order to use scenarios as a collaboration environment  
[11:39] for the different teams
[11:42] We also want to use that final human decision-making process  
[11:46] approving or not approving a scenario  
[11:48] in order to approve the agentic reasoning.  
[11:52] And the good news for all of you today is  
[11:54] that we just shipped scenario agents to everyone.  
[11:58] So please go and try them out at this DevCon.  
[12:00] And if you have any questions, come find us afterwards, we'll be happy to help.  
[12:04] Thank you for listening.
