# Code in Prod: AIP Evolve x Tampa General Hospital for Optimized Care | DevCon 6

- **Event**: `devcon6` (#6)
- **URL**: https://www.youtube.com/watch?v=WLleqr4GEAw
- **Duration**: `14:53` (`893`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=4`, `input_tokens=84240`, `output_tokens=4772`)

---

Here is a verbatim transcript of the audio from the specified video segment:

[00:00] Welcome to DevCon, everyone.  
[00:03] Um and for those of you visiting, welcome to New York City.  
[00:06] I am uh David Zier. I'm the medical director for Physician Advising Services at Tampa General Hospital.  
[00:13] Tampa General Hospital is one of the leading academic medical centers in the country.  
[00:18] It performs more solid organ transplants than any other institution.  
[00:23] When hospitals can no longer take care of their patients because it's too complex for them, they send those patients to Tampa General Hospital.  
[00:30] So, you can get a feeling for just how complicated our patients are, and this is relevant to our talk today because  
[00:38] that complexity generates these super voluminous and super complicated charts, right, for these patients.  
[00:48] So, our problem today  
[00:50] that we really want to solve at Tampa General revolves around something called a utilization review. So, this is something that  
[00:57] probably no one has heard of unless they're deep inside the administration of a hospital. So, a utilization review is basically something across between a clinical summary for a patient, and then also like  
[01:08] a legal brief to kind of justify why that patient needs the services that they need.  
[01:13] So, this utilization review basically is happening on every patient, probably multiple times a day at every single hospital. The reason why this is important is because these utilization reviews for the patient  
[01:25] really is going to determine for that patient, a,  
[01:28] you know, if they're going to have a major co-pay with their visit,  
[01:31] or the hospitalization,  
[01:33] or if they're going to have no co-pay. But even more important than that, it's going to really determine if they're going to qualify for services after they're discharged. Can they go to rehab? Can they get home services, right?  
[01:45] For the hospital, this utilization review is critical especially for financial payment, right? It's going to determine whether you get paid, what you get paid for,  
[01:54] uh if you get denied.  
[01:57] Um so, very critical.  
[01:59] Hospitals run on a margin of less than 2%.  
[02:02] So, there are hospitals that have gone out of business because their utilization practices were lackluster, basically. So, this is a very critical component.  
[02:10] So, it takes very specialized nurses to put this utilization review together. It requires going through the chart, and oftentimes the difference between  
[02:19] a patient being approved for a case  
[02:22] or for a service is really just one small nugget deep down in the chart somewhere in some deep note that's not maybe even a physician's note, right? So,  
[02:30] really to expect  
[02:32] humans to really be able to constantly go and dig through these charts to make sure that the patients qualify the for the optimal care is really like a limiting factor, right? And there's a lot of variability there. So, this is the perfect use case to really work with Palantir to really kind of improve these processes here.  
[02:51] So, not only  
[02:53] is that  
[02:55] just a utilization review, there are other types of reviews are pretty much the same as a utilization review. It just has a different audience,  
[03:03] but it's used for different purposes,  
[03:05] uh whether they can continue to stay in the hospital,  
[03:08] whether the case gets denied.  
[03:10] We continue to reassemble these clinical summaries over and over again for the purposes that we need. But basically, work that goes into diving into these charts is pretty much the same.  
[03:20] And I think you're kind of already starting to feel what the problem is going to be with this case, right?  
[03:25] So, we have to mention ontology for a second here, too, right? Because this this can't be like a simple data dive, right? We have to build that  
[03:34] that,  
[03:35] you know, that layer of relationships  
[03:38] and really create like a live patient,  
[03:40] right? So, you've got to connect this disease process  
[03:44] to this treatment to this billing code to this outcome, right?  
[03:49] So, that is really a big part of why it's been successful is really focusing on developing the ontology, right?  
[03:56] So, we love it. We've developed this  
[03:58] wonderful um AI
[04:04] My physician advisors, they they're they've increased their capacity almost fivefold because of this technology.  
[04:11] The utilization re- uh nurses have almost like increased their capacity tenfold, right?  
[04:16] Th- So we're addicted to this. We're not going to leave this, right?  
[04:19] So, but again, this is the warning, right? So in the prototype stage, AI is a magic. It's wonderful, right?  
[04:27] But then when you start mass deploying it, we got the bill, right?  
[04:31] And so this is where AIP Evolve really came in to save the day, right?  
[04:35] So it really helped us reduce those costs by almost about 70% through different modalities.  
[04:41] But I'm going to hand it over to Colton so he can go through the demo and talk more about this.  
[04:45] **Colton Rusch:** Yeah. Awesome. Thank you so much.  
[04:48] So, where I want to start, so basically to set a goal here, I want to show you what AIP Evolve looks like in product and how it's actually reducing costs without compromising quality.  
[04:57] Um so if we swap to the demo here, I can show you where I want to start with this.  
[05:01] Um so this is a notionalized version of where nurses and AI are collaborating on these reviews every day.  
[05:07] Um so you can see here, it's the Utilization Management Review Hub.  
[05:10] Um on the left, you can see the AI proposed utilization review.  
[05:14] So this is something that a nurse would go through, they'd revise, edit, accept it, send it off.  
[05:19] Um but then on the on the left, or sorry, on the right-hand side, you can see the corresponding patient chart.  
[05:25] So as David was saying, at scale, these are very very expensive to produce.  
[05:30] Um but at the same time, if we want to optimize for cost, we can't have cheaper AI at the expense of a worse clinical narrative being told, with worse evidence being selected.  
[05:39] So it's a really really delicate balance here.  
[05:42] Um so if we want to get into the actual tactical question of like, okay, what do we opt- optimize here? What are the levers we can pull?  
[05:48] We have to really understand how does a review get produced in the first place.  
[05:52] So what I'm showing you here is a utilization review's journey through the ontology as it's being manipulated by different human and AI actions.  
[06:01] So you can see a bunch of different automations are being called. It's a mixture of deterministic and agent-backed logic here.  
[06:08] Um and you can see as I go from left to right, as work is handed off between AI and humans, gets more and more complex.  
[06:14] And this is just for utilization reviews.  
[06:17] That's not the only thing that's happening at TGH. This is connected to all sorts of upstream and downstream processes, things like patient authorization, things like documentation processing.  
[06:27] So it's really hard, as we take a look at this full end-to-end picture from kind of this perspective,  
[06:31] it's hard to say, "Okay, let's just zero in on one of these nodes and say, 'Okay, let's swap to from from a really expensive model to a cheaper model.'"  
[06:40] Because how do we know how that's going to affect the downstream decisions that are being made based on the final review result?  
[06:47] How do we know how different variations in upstream logic are going to change how these reviews are produced, how these different models are going to perform, or whatever the optimization might be?  
[06:56] So as David was saying, because all of this complexity is modeled in the TGH ontology,  
[07:01] that means we can reason across this complexity and actually make intelligent optimizations.  
[07:06] So what I want to show you next is the result after we pointed AIP Evolve at this really really complex UM review system.  
[07:14] It came back with its deconstruction of how data was flowing through the system, places where we're using LLMs, how that varied conditionally across different branches of logic.  
[07:23] And then it came up with its sense of what were the top optimization opportunities for us,  
[07:28] what were the the the kind of highest leverage points where we could optimize.  
[07:31] We took each of these and ran it through different AIP Evolve optimizations.  
[07:36] And I'm really excited to show you some of the results for for these, and I want to start with this first one it proposed,  
[07:41] the thing the thing it thought was the highest potential savings opportunity, which is for one of these criteria matching agents.  
[07:47] Essentially taking some some guidelines and

<!-- segment 07:40-11:40 (untrimmed overlap) -->
Here is the verbatim transcript of the spoken words in the specified video segment:

[07:40] **Speaker:** first one it proposed, the thing the thing it thought was the highest potential savings opportunity, which was for one of these criteria matching agents, [07:45] essentially taking some some guidelines and uh determining whether or not it applied for a certain patient, coming up with that synthesized utilization review narrative. And [07:55] after running Evolve on this part of this agent, um it was able to identify that there were two places [08:00] where we were using Claude Sonnet and we could actually replace that entirely with GPT-5 mini [08:10] for an overall reduction of 68% lower cost here. With some trade-off on some latency, [08:15] which we were kind of okay with, uh but ultimately Evolve was saying this is equivalent or better performance. So [08:25] I'm sure many of you are thinking, okay that sounds great, but you probably could have told me that Sonnet is more expensive than GPT-5 mini. Like, how do we know that this is the right [08:30] place to land for this? Uh how do we know this optimization is trustworthy? So as we scroll through, we can see some more details here. [08:35] First there's that model swap that I just mentioned, but also it came with this prompt optimization that made GPT-5 mini more performant as compared to Sonnet. [08:45] So we can talk more about that in a second. And then it goes into how Evolve validated it. So, there are two components to this. The first is the one I already mentioned in the prior demo. So that's this test case selection piece. [08:55] Evolve intelligently came up with different realistic test cases rooted in real ontology data, real production runs [09:05] that covered different cases of complex different inputs here. So from different units, uh from different levels of complexity in the notes, [09:10] different uh you know volumes of notes here. So it was really trying to exercise this particular piece of logic and see where would it fail, where would it be fine. And this was one means by which Evolve could do side-by-side comparisons, [09:20] see how the unoptimized version was performing, how the optimized version was performing, and then make adjustments from there. But [09:30] ultimately the question that really matters here is does a nurse on the other end of the system who's reading these utilization reviews actually trust the outputs? And Evolve is smart enough to recognize as that as well. And so [09:40] that brings us to the second part of how Evolve helped us validate these results here. In the course of this optimization, [09:50] Evolve built out this application you're seeing on the screen here. It's a fully custom OSDK application built on the TGH ontology, where Evolve sampled a list of different test cases it wanted expert review on. It placed them in this interface where it gave the old version of the outputs versus the new optimized version of the outputs, [10:05] gave its analysis here sort of on the bottom, but it situated all of that within the actual ontology context of in this example, the patient's chart, the notes, the labs, etc. [10:15] that are most relevant for someone judging these two outputs. And then it has this interface here where an expert could go in, leave their feedback, their pass/fail results here on this optimization, [10:25] uh test case by test case. And we were able to give this to one of our experts at TGH who could give feedback on all of these outputs. [10:35] Um, and I want to show you briefly just what this iteration looked like as Evolve optimized progressively through multiple iterations. So, here's the agent graph, the lineage here of each optimization step Evolve took. Again, it's very very complex. It's a bit more complex than the last uh demo you just saw. [10:45] Um, but if I go and expand this, you can see really everything that Evolve tested. So, [10:50] one thing I'd like to highlight is essentially Evolve screened a whole different uh suite of models. It tried across providers: [11:00] GPT-4.1, Mini, uh some nano models on the later generations, Claude Haiku, Gemini Flash, etc. And then from there, based on both the evals and the expert feedback, it was able to rule out certain options, [11:10] keep some for further optimization. And you can see as I scroll here uh you'll see it gets more and more complex as Evolve started to take each of these different options separately, [11:20] then optimize the prompts for them, each suited to whatever model we were swapping to, whatever gains it thought we could get. And that's what progressed us towards this final proposal. [11:30] Um, and ultimately, just to show you what the prompt changes sort of looked like here: On the left side, you can see the old unoptimized version of the AIP logic. On the right, you can see the optimized version using G—
[11:30] **Colton Rusch**: Just to show you what the prompt changes sort of looked like here. On the left side, you can see the old, unoptimized version of the AIP logic. On the right, you can see the optimized version using GPT-5 mini.  
[11:41] The Sonnet version of the prompt had some uh some prompting, some some rules here, some some ontology context.  
[11:47] After Evolve took a crack at optimizing this function, it came up with this much more detailed prompt that really gets into the heart of what do end users, what do experts and nurses actually care about when they're reading these utilization reviews. So, you can see this prompt goes into all sorts of detail around the tone,  
[12:03] details to include and exclude, uh you know, all all sorts of ways of structuring these utilization reviews so it's most parseable for the end user on the other side of it. Um and so, through this iteration, we were able to get to the point where Evolve produced this vastly cheaper version. It was 68% lower compute costs.  
[12:19] Um but at the same time, after we did this expert side-by-side review, we found that 90% of the time our expert preferred the optimized version over the unoptimized version. So, we got lower quartz- cost and better quality at the same time.  
[12:33] That's just one form of optimization that Evolve can do, again. Uh this was prompt tweaking and model tuning and finding the right size of model for the use case.  
[12:42] But we also threw some other kinds of optimizations at Evolve for the same utilization review workflow. I'd like to show you one of them because this is a bit different.  
[12:50] This is a place where Evolve took a look at where we were using AI across the system. It found a place in particular, we were using GPT-4.1 in this instance. And after analyzing the ontology, the different  
[13:03] semantic relationships we had, the c- some of the documentation that was in there about, you know, uh in in the logic, uh we were able to get Evolve to determine that maybe we didn't need AI at all.  
[13:13] And in the course of this evolution, Evolve built out a fully deterministic TypeScript-backed function that it tested and validated with evals and then registered that function in the ontology, swapped it out conditionally within this AIP logic. And it found that 84% of the time we could totally change from using AI and using GPT to using just this deterministic piece of TypeScript.  
[13:36] Um, and that would cut hundreds of thousands, if not millions of calls that we were making to GPT.  
[13:42] Um, and in doing so, reduce the cost further. Um, and so, I think the main point I want I'm trying to get across here is Evolve is this engine that will spawn agents to optimize for you, but it's optimizing  
[13:54] with regards to what your actual objectives are. It wants to maximize the value that you're producing with AI. And then sometimes that looks like swapping models, sometimes that looks like optimizing prompts.  
[14:04] But also it could mean getting rid of AI entirely, because all of those are implementat- implementation details that sit below the real value that AI can deliver for your organizations. So,  
[14:14] super excited by some of these results we're seeing with TGH. I think to close this out, I'd love to hand it back to David.  
[14:19] **David Satcher**: Sure, yeah. So, I think you can see the use case very clearly here. So, we know this is an inevitability for every single hospital. They're going to have to go down this route. So, at TGH, we just want to help develop those blueprints, right? So, what you can do with this is just replace these arcane processes with AI-leveraged processes that work better, and then you can redeploy those resources to what matters most, and that's direct patient care, and then having our clinicians, our physicians really spend more time with their patients instead of all this administrative work for the teams. So, I thank you guys so much.
