---
event: devcon7
index: 3
video_id: Y8noCH9zjLk
title: "Own Your Evals | DevCon 7"
url: https://www.youtube.com/watch?v=Y8noCH9zjLk
duration: 15:07
session_type: deep-dive
speakers:
  - name: Asbjørn
    role: Software engineer, Palantir
  - name: Ankit
    role: Software engineer, Palantir
  - name: Faisal
  - name: Christian
products: [AIP, Ontology, Scenarios, AIP Evolve, Agent Manager]
organizations: [Palantir]
summary: Asbjørn, Ankit, Faisal and Christian argue that organizations must own their evals because public benchmarks are static proxies that cannot say which model gets passengers home. Using the airline rebooking agent from the previous talk, they show how production sessions captured through the Ontology become test cases, how graders run inside Ontology scenarios, and how a new Ontology snapshotting feature replays the exact world state so tests stay valid when data changes. AIP Evolve then runs experiments and a model sweep to propose a cheaper model and a logic fix that passes all eval cases. They tie this to sovereignty and a single connected loop for operations and model training.
keywords: [evals, benchmarks, sovereignty, ontology, scenarios, ontology snapshotting, aip evolve, agent manager, grader, test cases, rebooking agent, optimization]
source: palantir/raw/talks/devcon6-7/transcripts/devcon7-03-Y8noCH9zjLk.md
corrections: 8
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Own Your Evals | DevCon 7

## TL;DR
- Public benchmark charts measure proxies; only the organization can fill in rows such as passengers arriving on time, and each of many agents needs its own evals.
- Every agent session runs against the Ontology, so telemetry captures every tool call, edit and event, including human corrections, with the same security standards.
- Scenarios let teams freeze and replay moments or stage hypothetical ones, and Evals grade both outcome and path across any model available in AIP.
- Evals run in an Ontology scenario so agent edits stay isolated from production data; graders are custom logic functions.
- A new Ontology snapshotting feature captures the Ontology state at the time of an agent run and replays it before grading, keeping test cases valid when the world changes.
- AIP Evolve runs experiments and a model sweep; in the demo it proposed a cheaper model plus a logic fix that passed all eval cases.

## Outline
1. [00:00-00:10] Introduction
2. [00:10-03:31] Why measure agents on real work
   2.1 [00:31-01:18] The rebooking example and benchmark charts
   2.2 [01:18-02:50] Proxies versus outcomes
   2.3 [02:50-03:31] Many agents, static benchmarks, changing world
3. [03:31-05:54] Sovereignty and platform building blocks
4. [05:54-12:18] Demo: from production session to a stable eval
   4.1 [05:54-07:49] Reviewing the session and adding a test case
   4.2 [07:53-09:07] The eval suite and grader
   4.3 [09:07-10:36] When the world changes the test breaks
   4.4 [10:36-12:18] Ontology snapshotting
5. [12:18-14:03] AIP Evolve
6. [14:03-15:07] Recap

## Transcript

### [00:00-00:10] Introduction

[00:00] **Asbjørn:** Hi everyone, my name is Asbjørn, and I'm a software engineer at Palantir.

[00:04] **Ankit:** Hi, I'm Ankit, and I'm a software engineer at Palantir.

### [00:10-03:31] Why measure agents on real work

[00:10] **Ankit:** Our goal with AI is for it to do the work that actually matters to us, and drive the outcomes that we care about in our organizations. We want AI to get better at doing that work over time, and for that to happen, we need to be able to measure AI agents. So what does it take to measure agents doing real work?

[00:31] **Ankit:** We just saw a good example of this. A few minutes ago, we saw an agent that worked through rebooking passengers after a ground stop at Newark. The agent came back with a plan: 104 proposed booking changes. But was that plan any good? Did all the passengers end up on the right flights? Would a different model have done better? If the agent got anything wrong, how would we know? And how do we make sure it doesn't repeat those mistakes in the future?

[00:58] **Ankit:** When we think about evals, we might think about a chart like this one: a bunch of models across the top, a bunch of benchmarks down the side, and a score in every cell. Things like proxies for knowledge work, computer use, something like Humanity's Last Exam, and the scores are really impressive. So which of these models would have done a better job rebooking those passengers?

[01:25] **Ankit:** If we look at what's actually on this chart, it's measuring proxies for the things that we care about. Our organizations definitely do things like knowledge work and multidisciplinary reasoning, but nobody running an airline is thinking about the score on the eval for Humanity's Last Exam as what matters for their agents. They're thinking about how many passengers arrived on time, and how fast the stranded ones got home. A hospital is thinking about how quickly patients were seen and how quickly they were able to be discharged. So if we add those to the chart, what we get is a question mark for every single cell. None of these benchmarks can tell you which model is going to get your passengers home. The only one who can fill in these rows is you.

[02:15] **Ankit:** So what would it take to actually fill in these rows? Let's take passengers arriving on time. That's not one decision, it's the result of thousands of decisions every day across crew scheduling, gate operations, rebooking, and more and more of these decisions are being made by agents. So you might have a rebooking agent whose job is getting every passenger on the right flight, and you might have a crew recovery agent where the job is keeping every crew legal and within their timeouts. Those agents are going to have different test cases, different ways they fail, and different definitions of good. And that's true everywhere, from the factory floor to the hospital bed. You end up with hundreds of agents, and every one of them needs evals of their own.

[03:00] **Ankit:** And here's the thing about those benchmarks: every benchmark on that chart is static. It's the same questions in an isolated environment. But your agents don't get to work in a world that holds still. Your data and your business are constantly changing, and your agent is making decisions in the middle of all of that, right alongside your people who are stepping in and steering the agent as it goes. So if you want to know whether that agent is actually good, you have to measure it in that world.

### [03:31-05:54] Sovereignty and platform building blocks

[03:31] **Ankit:** This is what we mean when we talk about sovereignty. It's all about owning what makes your organization uniquely successful. And that's exactly what we've been building at Palantir. It starts with the Ontology, because that is where your context, logic, and actions already live. Every agent session runs against the Ontology, which means telemetry captures everything that happened automatically, and importantly, with the same security standards as [source text cut here] every tool call, every edit, every event, including every time a human had to correct the agent. Your best test cases are already sitting in your production workflows.

[04:13] **Ankit:** On top of that, Scenarios let you freeze any moment and replay it. Or, you can stage a moment that hasn't happened yet, like an airport going dark for a full day, to make sure your agent does the right thing in these black swan events.

[04:30] **Ankit:** Then, Evals lets you grade every run against your own definition of good, both whether the agent ended up in the right place, and whether it took the right path to get there.

[04:43] **Ankit:** And because AIP lets you use any model, every benchmark you build works across all of them.

[04:50] **Ankit:** These building blocks are particularly important in the context of sovereignty, because this extends into the loop you need to train your own model and improve it over time.

[04:59] **Ankit:** We don't think of this as a single model artifact being produced, but a loop that includes everything from curating training data to the process of training, to the deployment for inference, evaluation, and identifying the data for the next iteration. All this powered by the Ontology.

[05:18] **Ankit:** And of course, because your operations run on the Ontology as well, we also have that loop: getting the right context, making a decision, taking action, and then improving the next decision.

[05:29] **Ankit:** These two loops are the flywheels for outcomes.

[05:34] **Ankit:** But, in the world of agents, these aren't two separate loops. They are one single loop that is connected end-to-end.

[05:43] **Ankit:** This is what enables you to build towards outcomes. Now, see it in action, Asbjørn will walk us through a demo.

### [05:54-12:18] Demo: from production session to a stable eval

[05:54] **Asbjørn:** Okay, so let's have another look at this rebooking agent that we saw earlier. And we see here there's a ground stop in effect, and the agent is tasked with rebooking all these passengers and maybe booking a hotel for them.

[06:04] **Asbjørn:** So, the agent does a bunch of tool calls, looks at the data, and finally it submits this rebooking plan right here.

[06:13] **Asbjørn:** And what's interesting about this particular case is that we see the human operator was not really satisfied with this, and they suggest instead rebooking this one passenger onto tonight's flight instead of overnighting them.

[06:24] **Asbjørn:** So, the agent reacts to that, and then finally submits a new rebooking plan, which takes this into account.

[06:32] **Asbjørn:** And this is not really what we would want, because ideally we would have the agent just solve this correctly in the first round. So, how can we improve on this?

[06:40] **Asbjørn:** Well, one good step is if we have some way of measuring whether the agent is actually able to achieve this outcome, and then later on we can go on optimizing and improving the agent until it's able to solve this.

[06:51] **Asbjørn:** So, let's look a little bit under the hood at what's going on in Agent Manager. So, in here, we can see some more detailed information about exactly what the agent does.

[06:59] **Asbjørn:** We can enter the debug session view, where we get even more granular information about everything that happened. Essentially, we have here everything we need to figure out exactly what went wrong with this rebooking agent.

[07:11] **Asbjørn:** And crucially, we can also add this session directly as a test case.

[07:15] **Asbjørn:** So, let's add this here. And now what I'm showing you here is the most manual way we can do this. Later on, you're going to see how this can be automated in a different keynote.

[07:25] **Asbjørn:** But we see that the input args for the agent have been captured automatically, as well as the trace ID. And what we need to do as the human operator is essentially say, "What does success look like to me? What did I want the agent to achieve?"

[07:37] **Asbjørn:** And in this case, I can say that I wanted this passenger to be put on this flight ID in this cabin. Let's grab the passenger here, this one. And we can save [source text cut here]

[07:53] **Asbjørn:** So let's hop into our eval suite, and you'll see I've set this up a little bit ahead of time. But what we have here is a simple grader here, which was called Check allocation, and it just checks whether the expected flight ID is assigned to this booking ID that we just set.

[08:08] **Asbjørn:** And now, the great thing about evals is that every single test case is executed in an Ontology scenario. And what that means is that the agent gets to see the Ontology as normal. It can read the data just as it would in production, but all of its edits are isolated to this scenario context. And that means that we can just let the agent roam freely and repeat it as many times as we want without worrying about it polluting our real production data.

[08:31] **Asbjørn:** And crucially, it also means that after the agent ran, we can look at the scenario, look at all the changes made, and use that to grade the agent. And that's exactly what we're doing here. So this is a simple logic function that checks that this allocation is correct. But essentially the idea here is just that you define your grader based on whatever your organization needs, so you're able to define exactly what your success criteria is.

[08:54] **Asbjørn:** So now, we have this test case and I ran this ahead of time, and we can see in here that this is failing. And that's exactly what we want because that's what we just saw in production. We saw that the agent was not able to get this right in the first place.

[09:07] **Asbjørn:** So this is a really strong starting point. Now we have a measure of success. But what happens tomorrow? What happens when the world changes? The Ontology changes, and what the agent sees is going to be different. How is that going to affect the agent?

[09:20] **Asbjørn:** So, let's see, for example, if we took this flight to Boston and we canceled it.

[09:29] **Asbjørn:** And then this San Francisco flight, let's release some seats on that one.

[09:34] **Asbjørn:** And now, even though the agent is exactly the same, the state of the world has changed and that means that the agent's entire decision tree is going to look different because it's going to see a different world. And I went ahead and ran this ahead of time here. And what we see now is that, interestingly, this exact same agent is now able to get this passenger correct in the first attempt.

[09:54] **Asbjørn:** So what does this mean? Well, it would appear as a good thing that the agent can solve it now, but actually it means that the test case we just built before is now invalid, and it's subject to change whenever the real world around the agent changes.

[10:07] **Asbjørn:** And this is what we set out to fix. And this is actually an issue we see all the time in production when evaluating agents. Agents are always part of a big system and you see anything in the world changing, it's really difficult to know what was actually because of the agent, and when you make a change to the agent, how can you then know that it was, in fact, your change that fixed it and not just the world changing.

[10:26] **Asbjørn:** And I actually have evidence for this as well. We went ahead and ran this evaluation suite with this new changed state. And now you see that all of a sudden, these eval cases are all passing.

[10:36] **Asbjørn:** So, okay. What can we do to fix this? Well, we're really excited about introducing this new feature called Ontology snapshotting. And what it allows us to do is to capture the state, a snapshot of the Ontology at any point in time and then replay that state later on.

[10:50] **Asbjørn:** So, every time this agent runs, we capture this snapshot, and we can then replay this snapshot by adding this setup action here. So, this is an action that fires inside of the scenario before the agent runs, and we can just take the agent's trace ID, add it here, and let's save that.

[11:07] **Asbjørn:** So, now we know that this state is going to be replayed every time the agent is graded. Let's just have a look at what this is actually doing in here. Let me refresh here.

[11:17] **Asbjørn:** So, we see now, this is the difference between the snapshot state that we saved earlier and the production state as it currently is. So, this flight used to be scheduled, but we canceled it. And this was the San Francisco flight that used to have zero available seats, but now it has 12.

[11:31] **Asbjørn:** So, what we need to do before running the agent is to reset to this snapshot state and that way we can guarantee that what the agent ends up seeing is exactly the same as it saw in the real [source text cut here]

[11:41] **Asbjørn:** So, we've gone ahead and run this ahead of time, and we see now in the snapshotting case here, this is failing every single time. So, now we have a clear evidence of when the agent is failing, and we're actually able to repeat this as many times as we need through any amount of agent iterations until we can get this right.

[11:59] **Asbjørn:** And this is all based on our real data. This is based on stuff we saw happen in production and what is going on in our real Ontology with our real business events.

[12:08] **Asbjørn:** And this is really the way that we can then take control of this data and sort of compound that over our own organization and make sure that we can grow value through this eval suite.

### [12:18-14:03] AIP Evolve

[12:18] **Faisal:** Cool. So, we've seen taking the production traces of our agent, capture the things that matter and what it interacted with, and snapshot the world around it so that we can then accurately measure the work that it's doing and then see if it is able to complete that task successfully.

[12:37] **Faisal:** Can you show how we can now take that baseline of measurements that we've set up and use it to actually improve this agent, and how AI can help us in that process as well?

[12:48] **Christian:** Yes, absolutely. So, we have this tool called AIP Evolve, which is our AI optimization engine. And what it allows you to do is to select a target and select anything you want to optimize for, and then it'll automatically run a bunch of experiments and try to improve.

[13:04] **Christian:** So, for this, let's select this rebooking agent. And let's say we want to optimize eval scores for this. And then we have a bunch of options with respect to exactly how do we want Evolve to run these experiments? In the interest of time, I ran this ahead. And let's look at what Evolve came up with.

[13:21] **Christian:** So, if we enter the agent graph here first, we can see all the experiments that Evolve kicked off. And we see that it's running these experiments trying to figure out what is the bug in the agent. Like, what is the logic issue that we could fix to make sure that it actually solves this rebooking correctly in the first go? And also does a model sweep, tries out some different models and sees if maybe that can improve on the score.

[13:43] **Christian:** And finally we see that Evolve submits this proposal of changes where it's able to swap to a cheaper model, as well as fix the logic in the agent to improve it, which is actually able to let us pass all of our eval cases now. So, we both have a cheaper agent and a better agent that actually accomplishes what we define as our success criteria.

### [14:03-15:07] Recap

[14:03] **Faisal:** All right. So, we were able to go from capturing production traces based on the Ontology data that we have, to being able to convert those into measurements of success that's relevant for our task. Then, use Ontology snapshotting and Scenarios to make sure that those measures are actually correct, even as the world underneath us changes. And then, finally, use AIP Evolve to be able to optimize those evals that we've put in place to make sure that we are actually improving our agent over time.

[14:35] **Faisal:** Cool. If we could go back to slides. This is what it means to be able to own your evals, and how that translates to owning your alpha. It lets you measure what actually matters, starting from the outcomes. It lets you then capture everything across your agentic workflows with the Ontology as the foundation. And finally, it makes sure that the next decision is better than the current one, so your agents are always improving.

[15:05] **Faisal:** Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Proposed booking changes in the rebooking plan | 104 | 00:31 |
| Demo scenario | Ground stop at Newark | 00:31 |
| Demo grader | "Check allocation": expected flight ID assigned to booking ID | 07:53 |
| World change in demo | Boston flight canceled; San Francisco flight seats from 0 to 12 | 11:17 |
| New feature | Ontology snapshotting (capture and replay Ontology state by agent trace ID) | 10:36 |
| AIP Evolve outcome | Proposal swaps to a cheaper model and fixes agent logic; all eval cases pass | 13:43 |
| Number of loops | Two loops (operations, model training) joined into one end-to-end loop | 05:34 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:10 | (unlabeled speaker) | Ankit | medium | Unlabeled and Speaker 1 text through 05:43 hands off to Asbjørn; Ankit is the other introduced presenter |
| 01:14 | humanity's last exam | Humanity's Last Exam | high | Known benchmark name |
| 03:31 | the ontology | the Ontology | high | Canonical name |
| 04:13 | scenarios | Scenarios | medium | Canonical product name |
| 07:53 | Speaker 1 | Asbjørn | medium | Sentence continues Asbjørn's demo from 07:49 |
| 11:41 | (unlabeled speaker) | Asbjørn | medium | Continues the demo narration |
| 08:08 | in in an ontology scenario | in an Ontology scenario | high | Stutter and capitalization |
| 04:30 | Evals | Evals | low | Product name kept as spoken; may be AIP Evals |
