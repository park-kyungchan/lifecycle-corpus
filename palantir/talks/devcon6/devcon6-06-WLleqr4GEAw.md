---
event: devcon6
index: 6
video_id: WLleqr4GEAw
title: "Code in Prod: AIP Evolve x Tampa General Hospital for Optimized Care | DevCon 6"
url: https://www.youtube.com/watch?v=WLleqr4GEAw
duration: 14:53
session_type: code-in-prod
speakers:
  - name: David Satcher
    role: Medical director for Physician Advising Services, Tampa General Hospital
  - name: Colton Rusch
products: [AIP, AIP Evolve, AIP Logic, Ontology, OSDK]
organizations: [Tampa General Hospital, Palantir]
summary: A Tampa General Hospital physician leader explains why utilization reviews are costly, high-stakes documents and how AI built on the hospital Ontology raised staff capacity. He says mass deployment brought large AI bills, and AIP Evolve cut them by almost 70 percent. Colton Rusch demonstrates Evolve on the Utilization Management Review Hub: a model swap and prompt rewrite cut cost 68 percent with expert review preferring the new version 90 percent of the time, and a deterministic TypeScript function replaced GPT calls in 84 percent of cases.
keywords: [tampa general hospital, utilization review, aip evolve, cost optimization, model swap, prompt optimization, expert review, osdk application, deterministic function, ontology, healthcare, evals]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-06-WLleqr4GEAw.md
corrections: 9
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Code in Prod: AIP Evolve x Tampa General Hospital for Optimized Care | DevCon 6

## TL;DR
- Tampa General Hospital performs more solid organ transplants than any other institution, producing very large and complex patient charts.
- Utilization reviews, part clinical summary and part legal brief, determine co-pays, post-discharge services and hospital payment; hospitals run on margins under 2%.
- With the Ontology-based system, physician advisors increased capacity almost fivefold and utilization review nurses almost tenfold, but mass deployment brought large AI costs.
- AIP Evolve reduced those costs by almost 70% through several modalities.
- A model swap from Claude Sonnet to GPT-5 mini plus an optimized prompt cut cost 68%, and an expert at TGH preferred the optimized output 90% of the time.
- Evolve built a deterministic TypeScript function that replaced GPT-4.1 calls in 84% of cases, cutting hundreds of thousands to millions of calls.

## Outline
1. [00:00-04:41] Tampa General Hospital and the utilization review problem
   1.1 [00:06-00:38] Hospital background
   1.2 [00:48-02:10] What a utilization review is and why it matters
   1.3 [02:10-03:20] Why it is hard for humans
   1.4 [03:25-04:19] Role of the Ontology and capacity gains
   1.5 [04:19-04:41] Cost problem and AIP Evolve
2. [04:45-07:06] Demo: Utilization Management Review Hub
   2.1 [04:45-05:42] Goal and the cost versus quality balance
   2.2 [05:42-07:06] A review's journey through the Ontology
3. [07:06-12:33] Optimization 1: model swap and prompt rewrite
   3.1 [07:06-08:30] Evolve's analysis and top opportunity
   3.2 [08:30-10:35] Validation with test cases and expert review application
   3.3 [10:35-11:30] Agent lineage and models screened
   3.4 [11:30-12:33] Prompt changes and results
4. [12:33-14:14] Optimization 2: replacing AI with deterministic code
5. [14:14-14:53] Closing

## Transcript

### [00:00-04:41] Tampa General Hospital and the utilization review problem
[00:00] **David Satcher:** Welcome to DevCon, everyone. And for those of you visiting, welcome to New York City. I am David Satcher [?]. I'm the medical director for Physician Advising Services at Tampa General Hospital. Tampa General Hospital is one of the leading academic medical centers in the country. It performs more solid organ transplants than any other institution. When hospitals can no longer take care of their patients because it's too complex for them, they send those patients to Tampa General Hospital. So you can get a feeling for just how complicated our patients are, and this is relevant to our talk today because that complexity generates these super voluminous and super complicated charts for these patients.

[00:48] **David Satcher:** Our problem today that we really want to solve at Tampa General revolves around something called a utilization review. This is something that probably no one has heard of unless they're deep inside the administration of a hospital. A utilization review is basically something across between a clinical summary for a patient and a legal brief to justify why that patient needs the services that they need.

[01:13] **David Satcher:** This utilization review is happening on every patient, probably multiple times a day at every single hospital. The reason why this is important is that these utilization reviews are really going to determine for that patient if they're going to have a major co-pay with their visit or the hospitalization, or if they're going to have no co-pay. But even more important than that, it's going to determine if they're going to qualify for services after they're discharged. Can they go to rehab? Can they get home services? For the hospital, this utilization review is critical especially for financial payment. It's going to determine whether you get paid, what you get paid for, if you get denied. So, very critical. Hospitals run on a margin of less than 2%. There are hospitals that have gone out of business because their utilization practices were lackluster. This is a very critical component.

[02:10] **David Satcher:** It takes very specialized nurses to put this utilization review together. It requires going through the chart, and oftentimes the difference between a patient being approved for a case or for a service is just one small nugget deep down in the chart, somewhere in some deep note that's not maybe even a physician's note. To expect humans to constantly go and dig through these charts to make sure that the patients qualify for the optimal care is a limiting factor, and there's a lot of variability there. So this is the perfect use case to work with Palantir to improve these processes.

[02:51] **David Satcher:** Not only that, there are other types of reviews that are pretty much the same as a utilization review. They just have a different audience and are used for different purposes: whether the patient can continue to stay in the hospital, whether the case gets denied. We continue to reassemble these clinical summaries over and over again for the purposes that we need, but the work that goes into diving into these charts is pretty much the same. And I think you're already starting to feel what the problem is going to be with this case.

[03:25] **David Satcher:** We have to mention the Ontology for a second, too, because this can't be a simple data dive. We have to build that layer of relationships and create a live patient. You've got to connect this disease process to this treatment to this billing code to this outcome. That is a big part of why it's been successful: focusing on developing the Ontology. So we love it. We've developed this wonderful AI [?]

[04:04] **David Satcher:** My physician advisors have increased their capacity almost fivefold because of this technology. The utilization review nurses have increased their capacity almost tenfold. So we're addicted to this. We're not going to leave this. But again, this is the warning. In the prototype stage, AI is magic. It's wonderful. But when you start mass deploying it, we got the bill. This is where AIP Evolve really came in to save the day. It helped us reduce those costs by almost about 70% through different modalities. I'm going to hand it over to Colton so he can go through the demo and talk more about this.

### [04:45-07:06] Demo: Utilization Management Review Hub
[04:45] **Colton Rusch:** Awesome. Thank you so much. To set a goal here, I want to show you what AIP Evolve looks like in product and how it's actually reducing costs without compromising quality. If we swap to the demo, I can show you where I want to start. This is a notionalized version of where nurses and AI are collaborating on these reviews every day. You can see here the Utilization Management Review Hub. On the left, you can see the AI-proposed utilization review. This is something that a nurse would go through, revise, edit, accept and send off. On the right-hand side, you can see the corresponding patient chart.

[05:25] **Colton Rusch:** As David was saying, at scale these are very, very expensive to produce. But at the same time, if we want to optimize for cost, we can't have cheaper AI at the expense of a worse clinical narrative being told, with worse evidence being selected. So it's a really, really delicate balance here.

[05:42] **Colton Rusch:** If we want to get into the tactical question of what we optimize here and what levers we can pull, we have to understand how a review gets produced in the first place. What I'm showing you here is a utilization review's journey through the Ontology as it's being manipulated by different human and AI actions. You can see a bunch of different automations being called. It's a mixture of deterministic and agent-backed logic. As I go from left to right, as work is handed off between AI and humans, it gets more and more complex. And this is just for utilization reviews. That's not the only thing that's happening at TGH. This is connected to all sorts of upstream and downstream processes, things like patient authorization, things like documentation processing.

[06:27] **Colton Rusch:** As we take a look at this full end-to-end picture, it's hard to say, "Let's just zero in on one of these nodes and swap from a really expensive model to a cheaper model," because how do we know how that's going to affect the downstream decisions that are being made based on the final review result? How do we know how different variations in upstream logic are going to change how these reviews are produced, how these different models are going to perform, or whatever the optimization might be? As David was saying, because all of this complexity is modeled in the TGH Ontology, we can reason across this complexity and actually make intelligent optimizations.

### [07:06-12:33] Optimization 1: model swap and prompt rewrite
[07:06] **Colton Rusch:** What I want to show you next is the result after we pointed AIP Evolve at this really, really complex UM review system. It came back with its deconstruction of how data was flowing through the system, places where we're using LLMs, and how that varied conditionally across different branches of logic. Then it came up with its sense of what the top optimization opportunities were, the highest-leverage points where we could optimize. We took each of these and ran it through different AIP Evolve optimizations. I'm really excited to show you some of the results, and I want to start with the first one it proposed, the one it thought was the highest potential savings opportunity, which is for one of these criteria matching agents. Essentially it takes guidelines, determines whether or not they applied for a certain patient, and comes up with that synthesized utilization review narrative.

[07:55] **Colton Rusch:** After running Evolve on this part of the agent, it was able to identify that there were two places where we were using Claude Sonnet, and we could replace that entirely with GPT-5 mini, for an overall reduction of 68% lower cost here. There is some trade-off on latency, which we were okay with, but ultimately Evolve was saying this is equivalent or better performance.

[08:25] **Colton Rusch:** I'm sure many of you are thinking, "That sounds great, but you probably could have told me that Sonnet is more expensive than GPT-5 mini. How do we know that this is the right place to land? How do we know this optimization is trustworthy?" As we scroll through, we can see some more details. First there's the model swap that I just mentioned, but it also came with a prompt optimization that made GPT-5 mini more performant as compared to Sonnet. We can talk more about that in a second. Then it goes into how Evolve validated it. There are two components to this.

[08:50] **Colton Rusch:** The first is the one I already mentioned in the prior demo, the test case selection piece. Evolve intelligently came up with different realistic test cases rooted in real Ontology data and real production runs that covered different cases of complex inputs: from different units, different levels of complexity in the notes, different volumes of notes. It was trying to exercise this particular piece of logic and see where it would fail and where it would be fine. This was one means by which Evolve could do side-by-side comparisons: see how the unoptimized version was performing, how the optimized version was performing, and then make adjustments from there.

[09:30] **Colton Rusch:** Ultimately the question that really matters here is whether a nurse on the other end of the system who's reading these utilization reviews actually trusts the outputs. Evolve is smart enough to recognize that as well. That brings us to the second part of how Evolve helped us validate these results. In the course of this optimization, Evolve built out this application you're seeing on the screen. It's a fully custom OSDK application built on the TGH Ontology, where Evolve sampled a list of different test cases it wanted expert review on. It placed them in this interface, where it gave the old version of the outputs versus the new optimized version of the outputs, and gave its analysis at the bottom. It situated all of that within the actual Ontology context, in this example the patient's chart, the notes, the labs and so on that are most relevant for someone judging these two outputs. Then it has this interface where an expert can go in and leave their feedback, their pass/fail results on this optimization, test case by test case. We were able to give this to one of our experts at TGH who could give feedback on all of these outputs.

[10:35] **Colton Rusch:** I want to show you briefly what this iteration looked like as Evolve optimized progressively through multiple iterations. Here's the agent graph, the lineage of each optimization step Evolve took. It's very, very complex, a bit more complex than the last demo you just saw. If I expand this, you can see everything that Evolve tested. One thing I'd like to highlight is that Evolve screened a whole suite of models. It tried across providers: GPT-4.1, mini, some nano models of the later generations, Claude Haiku, Gemini Flash, and so on. From there, based on both the evals and the expert feedback, it was able to rule out certain options and keep some for further optimization. As I scroll here, you'll see it gets more and more complex as Evolve took each of these different options separately and then optimized the prompts for them, each suited to whatever model we were swapping to and whatever gains it thought we could get. That's what progressed us towards this final proposal.

[11:30] **Colton Rusch:** Just to show you what the prompt changes looked like: on the left side, you can see the old, unoptimized version of the AIP Logic. On the right, you can see the optimized version using GPT-5 mini. The Sonnet version of the prompt had some prompting, some rules, some Ontology context. After Evolve took a crack at optimizing this function, it came up with this much more detailed prompt that really gets into the heart of what end users, experts and nurses actually care about when they're reading these utilization reviews. This prompt goes into all sorts of detail around the tone, details to include and exclude, and all sorts of ways of structuring these utilization reviews so they're most parseable for the end user on the other side. Through this iteration, we got to the point where Evolve produced this vastly cheaper version. It was 68% lower compute cost. At the same time, after we did this expert side-by-side review, we found that 90% of the time our expert preferred the optimized version over the unoptimized version. So we got lower cost and better quality at the same time.

### [12:33-14:14] Optimization 2: replacing AI with deterministic code
[12:33] **Colton Rusch:** That's just one form of optimization that Evolve can do. This was prompt tweaking and model tuning and finding the right size of model for the use case. But we also threw some other kinds of optimizations at Evolve for the same utilization review workflow. I'd like to show you one of them because this is a bit different. This is a place where Evolve took a look at where we were using AI across the system. It found a place in particular where we were using GPT-4.1. After analyzing the Ontology, the semantic relationships we had, and some of the documentation in the logic, we were able to get Evolve to determine that maybe we didn't need AI at all.

[13:13] **Colton Rusch:** In the course of this evolution, Evolve built out a fully deterministic TypeScript-backed function that it tested and validated with evals, then registered that function in the Ontology and swapped it in conditionally within this AIP Logic. It found that 84% of the time we could totally change from using AI and GPT to using just this deterministic piece of TypeScript. That would cut hundreds of thousands, if not millions, of calls that we were making to GPT, and in doing so reduce the cost further.

[13:42] **Colton Rusch:** The main point I'm trying to get across here is that Evolve is this engine that will spawn agents to optimize for you, but it's optimizing with regard to your actual objectives. It wants to maximize the value that you're producing with AI. Sometimes that looks like swapping models, sometimes that looks like optimizing prompts, but it could also mean getting rid of AI entirely, because all of those are implementation details that sit below the real value that AI can deliver for your organizations.

### [14:14-14:53] Closing
[14:14] **Colton Rusch:** I'm super excited by some of these results we're seeing with TGH. To close this out, I'd love to hand it back to David.

[14:19] **David Satcher:** Sure. I think you can see the use case very clearly here. We know this is an inevitability for every single hospital; they're going to have to go down this route. At TGH, we want to help develop those blueprints. What you can do with this is replace these arcane processes with AI-leveraged processes that work better, and then redeploy those resources to what matters most, which is direct patient care, and have our clinicians and physicians spend more time with their patients instead of all this administrative work for the teams. Thank you so much.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Hospital margin | Less than 2% | 01:59 |
| Physician advisor capacity gain | Almost fivefold | 04:04 |
| Utilization review nurse capacity gain | Almost tenfold | 04:11 |
| Overall cost reduction with AIP Evolve | Almost about 70% | 04:35 |
| Model swap | Claude Sonnet (two places) replaced with GPT-5 mini | 07:55 |
| Cost reduction from swap and prompt optimization | 68% lower cost (68% lower compute cost) | 08:00 |
| Expert preference | Expert preferred optimized version 90% of the time | 12:19 |
| Models screened by Evolve | GPT-4.1, mini, nano models, Claude Haiku, Gemini Flash | 10:50 |
| Deterministic replacement | TypeScript function replaced GPT-4.1 use in 84% of cases; hundreds of thousands to millions of calls avoided | 13:13 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:06 | David Zier | David Satcher [?] | low | Intro ASR reads "Zier"; later speaker label reads "Satcher"; surname unverified |
| 03:58 | wonderful um AI | wonderful AI [?] | low | Sentence trails off; about 6 seconds of audio appear missing between 03:58 and 04:04 |
| 04:11 | utilization re- uh nurses | utilization review nurses | high | Stutter |
| 07:40 | Duplicate overlap segment 07:40-11:40 | Kept the longer, timestamped version once | high | Chunk overlap removed |
| 05:19 | on the left, or sorry, on the right-hand side | on the right-hand side | high | Self-correction |
| 08:00 | GPT-5 mini | GPT-5 mini | medium | Model name as spoken; consistent in file |
| 11:00 | GPT-4.1, Mini | GPT-4.1, mini | medium | Listing of model families, partly unclear |
| 12:19 | lower quartz- cost | lower cost | high | ASR stutter |
| 13:13 | AIP logic | AIP Logic | high | Canonical name |
