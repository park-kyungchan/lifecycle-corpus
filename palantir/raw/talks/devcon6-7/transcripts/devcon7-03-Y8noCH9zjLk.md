# Own Your Evals | DevCon 7

- **Event**: `devcon7` (#3)
- **URL**: https://www.youtube.com/watch?v=Y8noCH9zjLk
- **Duration**: `15:07` (`907`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=4`, `input_tokens=85590`, `output_tokens=4902`)

---

Here is the verbatim transcript of the video segment provided:

[00:00] **Asbjørn:** Hi everyone, my name is Asbjørn, and I'm a software engineer at Palantir.  
[00:04] **Ankit:** Hi, I'm Ankit, and I'm a software engineer at Palantir.  
[00:10] Our goal with AI is for it to do the work that actually matters to us, and drive the outcomes that we care about in our organizations.  
[00:18] We want AI to get better at doing that work over time, and for that to happen,  
[00:23] we need to be able to measure AI agents.  
[00:26] So what does it take to measure agents doing real work?  
[00:31] We just saw a good example of this.  
[00:33] A few minutes ago, we saw an agent that worked through rebooking passengers after a ground stop at Newark.  
[00:39] The agent came back with a plan: 104 proposed booking changes.  
[00:44] But was that plan any good?  
[00:46] Did all the passengers end up on the right flights?  
[00:49] Would a different model have done better?  
[00:51] If the agent got anything wrong, how would we know? And how do we make sure it doesn't repeat those mistakes in the future?  
[00:58] When we think about evals, we might think about a chart like this one:  
[01:03] a bunch of models across the top,  
[01:05] a bunch of benchmarks down the side, and a score in every cell.  
[01:09] Things like proxies for knowledge work,  
[01:13] computer use,  
[01:14] something like humanity's last exam,  
[01:16] and the scores are really impressive.  
[01:18] So which of these models would have done a better job rebooking those passengers?  
[01:25] When we If we look at what's actually on this chart, it's measuring proxies for the things that we care about.  
[01:31] Our organizations definitely do things like knowledge work and multidisciplinary reasoning,  
[01:36] but nobody running an airline is thinking about the score on the eval for humanity's last exam  
[01:43] as what matters for their agents.  
[01:46] They're thinking about how many passengers arrived on time,  
[01:49] and how fast the stranded ones got home.  
[01:52] A hospital is thinking about how quickly patients were seen and  
[01:55] how quickly they were able to be discharged.  
[01:58] So if we add those to the chart,  
[02:01] what we get is a question mark for every single cell.  
[02:06] None of these benchmarks can tell you which model is going to get your passengers home.  
[02:11] The only one who can fill in these rows is you.  
[02:15] So what would it take to actually fill in these rows?  
[02:19] Let's take passengers arriving on time.  
[02:21] That's not one decision, it's the result of thousands of decisions every day across crew scheduling, gate operations,  
[02:27] rebooking,  
[02:28] and more and more of these decisions are being made by agents.  
[02:32] So you might have a rebooking agent whose job is getting every passenger on the right flight,  
[02:38] and you might have a crew recovery agent  
[02:40] where the job is keeping every crew legal and within their timeouts.  
[02:45] Those agents are going to have different test cases,  
[02:47] different ways they fail, and different definitions of good.  
[02:50] And that's true everywhere, from the factory floor to the hospital bed.  
[02:54] You end up with hundreds of agents, and every one of them needs evals of their own.  
[03:00] And here's the thing about those benchmarks: every benchmark on that chart is static.  
[03:06] It's the same questions in an isolated environment.  
[03:09] But your agents don't get to work in a world that holds still.  
[03:12] Your data and your business are constantly changing,  
[03:15] and your agent is making decisions in the middle of all of that,  
[03:19] right alongside your people who are stepping in and steering the agent as it goes.  
[03:24] So if you want to know whether that agent is actually good,  
[03:27] you have to measure it in that world.  
[03:31] This is what we mean when we talk about sovereignty.  
[03:34] It's all about owning what makes your organization uniquely successful.  
[03:40] And that's exactly what we've been building at Palantir.  
[03:44] It starts with the ontology, because that is where your context, logic, and actions already live.  
[03:50] Every agent session runs against the ontology,  
[03:54] which means telemetry captures everything that happened automatically, and importantly, with the same security standards as
[04:01] **Speaker 1:** Every tool call, every edit, every event, including every time a human had to correct the agent. Your best test cases are already sitting in your production workflows.

[04:13] **Speaker 1:** On top of that, scenarios let you freeze any moment and replay it. Or, you can stage a moment that hasn't happened yet, like an airport going dark for a full day, to make sure your agent does the right thing in these black swan events.

[04:30] **Speaker 1:** Then, Evals lets you grade every run against your own definition of good, both whether the agent ended up in the right place, and whether it took the right path to get there.

[04:43] **Speaker 1:** And because AIP lets you use any model, every benchmark you build works across all of them.

[04:50] **Speaker 1:** These building blocks are particularly important in the context of sovereignty, because this extends into the loop you need to train your own model and improve it over time.

[04:59] **Speaker 1:** We don't think of this as a single model artifact being produced, but a loop that includes everything from curating training data to the process of training, to the deployment for inference, evaluation, and identifying the data for the next iteration. All this powered by the ontology.

[05:18] **Speaker 1:** And of course, because your operations run on the ontology as well, we also have that loop: getting the right context, making a decision, taking action, and then improving the next decision.

[05:29] **Speaker 1:** These two loops are the flywheels for outcomes.

[05:34] **Speaker 1:** But, in the world of agents, these aren't two separate loops. They are one single loop that is connected end-to-end.

[05:43] **Speaker 1:** This is what enables you to build towards outcomes. Now, see it in action, Asbjørn will walk us through a demo.

[05:54] **Speaker 2 (Asbjørn):** Okay, so let's have another look at this rebooking agent that we saw earlier. And we see here there's a ground stop in effect, and the agent is tasked with rebooking all these passengers and maybe booking a hotel for them.

[06:04] **Speaker 2 (Asbjørn):** So, the agent does a bunch of tool calls, looks at the data, and finally it submits this rebooking plan right here.

[06:13] **Speaker 2 (Asbjørn):** Um, and what's interesting about this particular case is that we see the human operator was not really satisfied with this, and they suggest instead rebooking this one passenger onto tonight's flight instead of overnighting them.

[06:24] **Speaker 2 (Asbjørn):** So, the agent reacts to that, and then finally submits a new rebooking plan, which takes this into account.

[06:32] **Speaker 2 (Asbjørn):** And this is not really what we would want, because ideally we would have the agent just solve this correctly in the first round. So, how can we improve on this?

[06:40] **Speaker 2 (Asbjørn):** Well, one good step is if we have some way of measuring whether the agent is actually able to achieve this outcome, and then later on we can go on optimizing and improving the agent until it's able to solve this.

[06:51] **Speaker 2 (Asbjørn):** So, let's look a li- a little bit under the hood at what's going on in Agent Manager. So, in here, we can see some more detailed information about exactly what the agent does.

[06:59] **Speaker 2 (Asbjørn):** We can enter the debug session view, where we get even more granular information about everything that happened. Essentially, we have here everything we need to figure out exactly what went wrong with this rebooking agent.

[07:11] **Speaker 2 (Asbjørn):** And crucially, we can also add this session directly as a test case.

[07:15] **Speaker 2 (Asbjørn):** So, let's add this here. And now what I'm showing you here is the most manual way we can do this. Later on, you're going to see how this can be automated in a different keynote.

[07:25] **Speaker 2 (Asbjørn):** But we see that the input args for the agent have been captured automatically, as well as the trace ID. And what we need to do as the human operator is essentially say, "What does success look like to me? What did I want the agent to achieve?"

[07:37] **Speaker 2 (Asbjørn):** And in this case, I can say that I wanted this passenger to be put on this flight ID in this cabin. Um, let's grab the passenger here, this one.

[07:49] **Speaker 2 (Asbjørn):** And we can save
[07:53] **Speaker 1:** So let's hop into our eval suite, and you'll see I've set this up a little bit of ahead of time. Um, but what we have here is a simple grader here, which was called Check allocation, and it just checks whether the expected flight ID is assigned to this booking ID that we just set.

[08:08] **Speaker 1:** And now, the great thing about evals is that every single test case is executed in in an ontology scenario. And what that means is that the agent gets to see the ontology as normal. It can read the data just as it would in production, but all of its edits are isolated to this scenario context. And that means that we can just let the agent roam freely and repeat it as many times as we want without worrying about it polluting our real production data.

[08:31] **Speaker 1:** And crucially, it also means that we can, after the agent ran, we can look at the scenario, look at all the changes made, and use that to grade the agent. And that's exactly what we're doing here. So this is a simple logic function that checks that this allocation is correct. Um, but essentially the idea here is just that you define your grader based on whatever your organization needs, so you're able to define exactly what your success criteria is.

[08:54] **Speaker 1:** So now, we have this test case and um I ran this ahead of time, and we can see in here that this is failing. And that's exactly what we want because that's what we just saw in production. We saw that the agent was not able to get this right in the first place.

[09:07] **Speaker 1:** So this is a really strong starting point. Now we have a measure of success.

[09:11] **Speaker 1:** But what happens tomorrow? What happens when the world changes? The ontology changes, and what the agent sees is going to be different. How is that going to affect the agent?

[09:20] **Speaker 1:** So, let's see, for example, if we took this flight to Boston and we canceled it.

[09:29] **Speaker 1:** And then this San Francisco flight, let's release some seats on that one.

[09:34] **Speaker 1:** And now, even though the agent is exactly the same, the state of the world has changed and that means that the agent's entire decision tree is going to look different because it's going to see a different world. And I went ahead and ran this ahead of time here. Um, and what we see now is that, interestingly, this exact same agent is now able to get this passenger correct in the first attempt.

[09:54] **Speaker 1:** So what does this mean? Well, it would appear as a good thing that the agent can solve it now, but actually it means that the test case we just built before is now invalid, and it's subject to change whenever the real world around the agent changes.

[10:07] **Speaker 1:** Um, and this is what we set out to fix. And this is actually an issue we see all the time in production when evaluating a- agents. Agents are always part of a big system and you see anything in the world changing, it's really difficult to know what was actually because of the agent, and when you make a change to the agent, how can you then know that it was, in fact, your change that fixed it and not just the world changing.

[10:26] **Speaker 1:** Um, and I actually have evidence for this as well. We went ahead and ran this evaluation suite with this new changed state. And now you see that all of the s- all of a sudden, these eval cases are all passing.

[10:36] **Speaker 1:** So, okay. What can we do to fix this? Well, we're really excited about introducing this new feature called ontology snapshotting. And what it allows us to do is to capture the state, a snapshot of the ontology at any point in time and then replay that state later on.

[10:50] **Speaker 1:** So, every time this agent runs, we capture this snapshot, um and we can then replay this snapshot by adding this setup action here. So, this is an action that fires inside of the scenario before the agent runs, and we can just take the agent's trace ID, add it here, and let's save that.

[11:07] **Speaker 1:** So, now we know that this state is going to be replayed every time the agent is graded. Let's just have a look at what this is actually doing in here. Um, let me refresh here.

[11:17] **Speaker 1:** So, we see now, this is the difference between the snapshot state that we saved earlier and the production state as it currently is. So, this flight used to be scheduled, but we canceled it. And this was the San Francisco flight that used to have zero available seats, but now it has 12.

[11:31] **Speaker 1:** So, what we need to do before running the agent is to reset to this snapshot state and that way we can guarantee that what the agent ends up seeing is exactly the same as it saw in the real
[11:41] So, we've gone ahead and run this ahead of time, and we see now in the snapshotting case here, this is failing every single time. So, now we have a clear evidence uh of when the agent is failing, and we're actually able to repeat this as many times as we need through any amount of agent iterations until we can get this right.  
[11:59] And this is all based on our real data. This is based on stuff we saw happen in production and what is going on in our real ontology with our real business events.  
[12:08] Um, and this is really the way that we can then take control of this data and sort of compound that over our own organization and make sure that we can grow value through this eval suite.  
[12:18] **Faisal:** Cool. So, we've seen taking the production traces of our agent, capture the things that matter and what it interacted with, and snapshot the the world around it so that we can then accurately measure the work that it's doing and then see if it is able to complete that task successfully.  
[12:37] Can you show how we can now take that baseline of measurements that we've set up and use it to actually improve this this agent, and how uh AI can help us in that process as well?  
[12:48] **Christian:** Yes, absolutely. So, we have this tool called AIP Evolve, which is our AI optimization engine. And what it allows you to do is to select a target and select anything you want to optimize for, and then it'll automatically run a bunch of experiments and try to improve.  
[13:04] So, for this, let's select this rebooking agent. Um, and let's say we want to optimize eval scores for this. And then we have a bunch of options with respect to, like, exactly how do we want Evolve to run these experiments? In the interest of time, I ran this ahead. Um, and let's look at what Evolve came up with.  
[13:21] So, if we enter the agent graph here first, we can see all the experiments that Evolve kicked off. Uh, and we see that it's running these experiments trying to figure out what is the bug in the agent. Like, what is the the logic issue that we could fix to make it sure that it actually solves this rebooking correctly in the first go?  
[13:38] And also does a model sweep, tries out some different models and sees if maybe that can improve on the score.  
[13:43] Um, and finally we see that Evolve submits this proposal of changes where it's able to swap to a cheaper model, as well as fix the logic in the agent to improve it, which is actually able to let us pass all of our eval cases now.  
[13:56] So, we both have a cheaper agent and a better agent that actually accomplishes what we define as our success criteria.  
[14:03] **Faisal:** All right. So, we were able to go from capturing production traces based on the ontology data that we have, to being able to convert those into measurements of success that's relevant for our task.  
[14:15] Then, use ontology snapshotting and scenarios to be able to set make sure that those measures are actually correct, even as the world underneath us changes.  
[14:24] And then, finally, use AIP Evolve to be able to optimize those scores that we've those those evals that we've put in place to make sure that we are actually um improving our agent over time.  
[14:35] Cool. If we could go back to slides.  
[14:39] This is what we it means to be able to own your evals, and what how that translates to owning your alpha.  
[14:46] It lets you measure what actually matters, starting from the outcomes.  
[14:52] It lets you then capture everything across your agentic workflows with the ontology as the foundation.  
[14:58] And finally, it makes sure that the next decision is better than the current one, so your agents are always improving.  
[15:05] Thank you.
