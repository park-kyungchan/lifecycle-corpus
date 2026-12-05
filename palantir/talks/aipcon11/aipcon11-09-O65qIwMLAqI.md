---
event: aipcon11
index: 9
video_id: O65qIwMLAqI
title: "Sippin' Sovereignty | A Technical Deep-Dive on Sovereign AI"
url: https://www.youtube.com/watch?v=O65qIwMLAqI
duration: 14:42
session_type: interview
speakers:
  - name: Chad Wahlquist
  - name: Sid Singh
products: [Ontology, AI FDE, AIP Autopilot, AIP, Nemotron, NVIDIA NeMo Data Designer, NeMo Safe Synthesizer, cuOpt, NVIDIA NIM]
organizations: [NVIDIA, BP, USG, Airbus]
summary: Two Palantir engineers discuss deploying Palantir software at NVIDIA to support its supply chain, starting with a Genesis Week of Ontology design around an allocation problem. They describe feeding customer meetings into the Ontology as memory and integrating NVIDIA tools such as Data Designer, Safe Synthesizer, NIMs and Nemotron. They explain turning logged decisions into test cases and a held-out benchmark, and fine-tuning with DPO, SFT and low-rank adaptation. A small fine-tuned NVIDIA model outperformed the largest Nemotron model on their benchmark.
keywords: [forward deployed engineering, genesis week, ontology, supply chain, nvidia, nemotron, decision lineage, traces, benchmarking, validation set, fine-tuning, dpo, champion challenger, security]
source: palantir/raw/talks/aipcon11/aipcon11-09-O65qIwMLAqI.md
corrections: 22
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Sippin' Sovereignty | A Technical Deep-Dive on Sovereign AI

## TL;DR
- Palantir treats the first week at any customer as Genesis Week, spent on perfecting the Ontology: data ingestion, permissioning, and the nouns and verbs of the enterprise.
- At NVIDIA the Palantir team worked on a specific allocation problem, and built the workflow on day four or five once the Ontology was trusted.
- Meetings, emails and SME interactions were recorded with consent and put into the Ontology as memory, so design decisions trace back to something the customer said.
- NVIDIA tools (Data Designer, Safe Synthesizer, NIMs, Nemotron) were integrated into the workflow, running on NVIDIA GPUs and data centers on-prem.
- Logged decisions become useful once tied to a business outcome; good traces become test cases and a held-out validation set used as the benchmark.
- Fine-tuning used DPO plus SFT or low-rank adaptation to capture the judgment of about 20 expert supply chain planners.
- On their benchmark Ultra reached about 50% and Nano 33%, while the smallest model (Lightning 3.5b [?]) outperformed Ultra.

## Outline
1. [00:23-02:04] Forward deployed engineering, building product on site, Genesis Week
2. [02:04-04:17] Ontology design, data ingestion and customer memory
3. [04:17-05:52] Integrating NVIDIA's stack into the workflow
4. [05:52-07:32] Dog fooding, reliability and decision lineage from logs
5. [07:32-09:07] From traces to test cases, validation sets and benchmarks
6. [09:07-11:24] The system over the model, self-improving loops and fine-tuning technique
7. [11:24-12:39] NVIDIA supply, ecosystem data sharing and embedded security
8. [12:39-14:42] Model sizes, benchmark results and Champion Challenger for LLMs

## Transcript

### [00:23-02:04] Forward deployed engineering, product on site and Genesis Week

[00:23] **Chad Wahlquist:** Cheers, brother.

[00:23] **Sid Singh:** Cheers. When you're working in something which is super technical, number one, and then new, number two, there's only so many levers that a forward deployed engineer can pull at a customer on-site. And I think the true hallmark of a good forward deployed engineer is one who can feed that information back to the mothership, that learning back to product. And then the second thing is how do we bring product with us? And this is something that I think when you speak to OG Palantirians, they'll say, oh, we had product with us at BP, at the refinery, building up the product that we now use today.

[00:59] **Sid Singh:** And walking in those footsteps, we took our AIP Autopilot team to the NVIDIA customer on-site where they built the product while we were there. And it was incredibly difficult. It was long nights. It was a lot of questions to the customer. I think they got sick of us at some point. But after three to four days, we showed them a product which they were like, whoa, this is phenomenal. The amount of visibility that we could give them, the amount of levers that we could give them to use and implement the Ontology in a way such that you can actually create more intelligent decisions and just understanding how we can actually dive deeper into all of the techniques that NVIDIA has. Like all of the NeMo software that they have, Data Designer, how can we incorporate that in product? And then also, how can we apply that at NVIDIA itself? So all of those different things was incredible in four days. We treat the first week at any customer as Genesis Week. Genesis Week basically means we do nothing apart from perfecting our Ontology. That's number one, understanding input of the data, ingesting and understanding the data architecture that the customer has.

### [02:04-04:17] Ontology design, data ingestion and customer memory

[02:04] **Sid Singh:** Number two, understanding permissioning and how do we set up the stack in a way that the customer is comfortable with. And number three, what are the nouns and the verbs of the enterprise? In NVIDIA's case, there's obviously chips, there's contract manufacturers, there's suppliers, et cetera. And then what are the actions that these suppliers or supply chain planners are taking on a day to day basis?

[02:04] **Chad Wahlquist:** I think Jeff said there was like 600,000 parts in a Vera Rubin rack. You know, to get across contract manufacturer supply chains to get all that together. And that's just one product family.

[02:04] **Sid Singh:** Yeah, exactly. And they've got many product families, like you've got your Blackwells, your Hoppers and then your DGXs, et cetera. So, you know, the understanding and the general Ontology just blows up. But I think one has to be very intentional about what are we going there to solve. And we were going there to solve this very specific allocation problem. So you start there. You start there, understand what is the data that I need. You ask the data SMEs, the subject matter experts, ask them for data. And you ask them, what does this data mean? Like, what are the columns? Why does this where exist? Why does the data exist in such a shape? Ingest that, clean it and then create the Ontology. In the first week, we only really got into building the workflow on day four or five when we were confident with the Ontology.

[03:11] **Chad Wahlquist:** And I think that was cool because, I mean, I also heard you talking about how, you know, you're transcribing meetings, using Ontology where it's understanding what's going on versus what's been built. Even then throwing over to AI FDE and actually building, and instead of a taskless you to get a PR to review [?]. That whole flow is just mind blowing to me.

[03:11] **Sid Singh:** Absolutely. And I think NVIDIA themselves were impressed that we were, one, you know, with consent recording all of our meetings, recording all of the emails and, essentially, all of the interactions that we're having with the SMEs. And then, you know, putting that into the Ontology as memory. We're actually building up the memory that all of our forward deployed engineers on the team have, all of our PD people on the team have. And then putting that in the Ontology such that when we make a design decision, when we make an engineering decision, we are sure that we can trace it back to something the customer said.

[03:44] **Chad Wahlquist:** Which is incredible because hearing Jeff talk about that speed, the understanding, which is great. But we weren't just trying to build a typical Palantir, hey, we're going to go build.

### [04:17-05:52] Integrating the NVIDIA stack

[04:17] **Chad Wahlquist:** We were integrating NVIDIA's own products into this workflow along the way. So the Nemotron models, cuOpt, NIMs, I mean, like all the Data Designer stuff, maybe give a flavor of what that would look like. Because that's pretty unique that a customer has a set of, you know, great products they already have. And we can actually have this one plus one equals three with our product.

[04:17] **Sid Singh:** Yeah. It's great products and great people. I think we were personally impressed with just the amount of effort and people that NVIDIA invested in that on-site as well. We got face time with everyone from Data Designer to NIMs to Nemotron to Safe Synthesizer. And to give a flavor of why we needed these is because these are very specific pieces of software that are required for fine-tuning any model. Right. The issue that we were facing is that sometimes we just didn't have the scale of traces that we require for actually fine-tuning a particular model. And Data Designer does exactly that. And with the new AIP Autopilot product that we're releasing, and you might have seen in the demo today as well, we are actually ingesting the Data Designer product to actually go in and amplify the signal that we're getting from the ground. Right. And then sometimes that signal might be noisy. Sometimes that signal might contain things that we don't want. And in that case, we then use Safe Synthesizer from NVIDIA as well, where we can use GPU driven ways to actually clean the samples that we're feeding to the fine-tuned model. And then we go into NIMs and then Nemotron. But in all of this, we're also running on NVIDIA GPUs and NVIDIA data centers too.

[05:22] **Chad Wahlquist:** Right. So you've got all of those things coming together.

[05:22] **Sid Singh:** Exactly. And we're building all of this on-prem at NVIDIA. NVIDIA owns the entire architecture. They own the software, they own the architecture, they own their own models and their own intelligence to make better decisions in the future.

### [05:52-07:32] Dog fooding and decision lineage

[05:52] **Chad Wahlquist:** Which is cool. I mean, I love the cyclical nature here of that, like in order to produce more chips for everyone in the AI infrastructure build out that is happening. Yeah. They need this to happen to make sure that we get more supply at the right time at the right place. And so the fact that we're dog fooding this at the most fundamental core level between Palantir and NVIDIA, that then drives the rest of the AI infrastructure, is pretty magical.

[06:23] **Sid Singh:** I think it is magical. And I think the North Star that we landed on site with was the fact that NVIDIA cares so much about reliability.

[06:23] **Chad Wahlquist:** What's probably one of the one or two most interesting things you learned along the way through this process at a technical level?

[06:23] **Sid Singh:** I think the most interesting thing that we learned was the fact that every single decision that one user makes is only a log until you actually associate it with a business outcome. We have an AIP logs export feature, which allows you to basically export all of the LLM logs that any user on any project is making. And those are logs until you actually go in and see these four or five different traces. Well, I can actually trace that, or maybe call it decision lineage, I can trace that all the way to a business outcome of my fulfillment went up or down.

[07:00] **Chad Wahlquist:** Right. So you're saying I get all the data together. I have an LLM set of traces that's helping me, the chain of thought reasoning essentially. It says, OK, if I do these things, I think this will happen. And then what actually happens?

[07:00] **Sid Singh:** Exactly.

[07:00] **Chad Wahlquist:** And so you're actually getting the cause and effect. We talk about this a lot internally, but maybe we can talk about it externally here, is just like the benchmarking instead of benchmarking [?].

### [07:32-09:07] From traces to test cases and benchmarks

[07:32] **Chad Wahlquist:** Yeah. You know, like, OK, that sounds like a good slogan, but what does that mean to you?

[07:32] **Sid Singh:** Yeah. So once you have the logs, or once you have the training signal, you actually have a good understanding of what were good traces and what were exemplar traces. Right. And what you can do is you can use these traces to basically create test cases. Right. So the concept to go from traces to test cases means that if you have 100 traces and 30 of them are excellent, you have 30 test cases that you can essentially have as a validation set, which means that you just hold that out. You never send that anywhere else. You're never training on it. Every time you get a new model checkpoint, you check against those 30 test cases and see if your model performance went up or down. If it went down, it regressed, which means that model isn't good. You've got to retry. Right. And that is your benchmark. And over time, that 30 goes to 300 goes to 3,000. But more importantly, that is, number one, temporal, and number two, an accurate version of a benchmark for your enterprise and your workflow.

[08:02] **Chad Wahlquist:** Yeah, because I mean, this is some of the stuff we've seen, like even the replay, because there's the eval piece and the benchmarking. But it's also like, can I replay to build confidence, like past transactions and see, did I get the same thing? And it's something new that we have to think about with these stochastic models. Right. Is like, how do I actually understand what the real business impact is on a real business flow, not just on an eval either. Right. I think there's like multiple ways we have to evaluate this, because ultimately the goal is if we create this ecosystem, this continuous feedback loop, they should be getting better over time. Yep. Right. And that means you have to create a system, not just a model.

### [09:07-11:24] The system over the model, self-improving loops and fine-tuning

[09:07] **Sid Singh:** Exactly. Exactly. And I think the value is in the system itself, not in the model, because that model is going to change every quarter or every week if you want, or every day. So tuning and perfecting that system is where the forward deployed engineers can work with a customer on actually understanding, well, number one, we need to design the workflow in such a way that we are capturing the traces. Number two, we need to understand what does excellent look like? That means I need to speak to the customer and understand, well, you made this decision and this happened in your business. Is that a good thing or a bad thing? And how did this affect your bottom line or your top line? And then how do I go in and encode that logic back into the Ontology to understand, well, actually, I can now go through all of my thousands of traces and understand, okay, these things were similar to what that customer said, again, using that memory Ontology. And I can now say that let's put this in the validation set. Let's put this as your benchmark. And I think there's a lot more things that you can do regarding, once you have the system running, once you have this concept of self-improving loops, you can get really creative. I mean, we're not even there yet. And I think the analogy that I give to the supply chain folks is we are almost building a social media algorithm. Right. This system is going to get better as you use it. Like the algorithm gets better as you use it because we're capturing all of the information that makes it better. And there's other techniques. I mean, NVIDIA has helped us understand quite a lot about how do we actually do this fine-tuning process and also just generally about fine-tuning an oral [?]. And in the particular NVIDIA example, we use two techniques, namely number one, which is called DPO. It was basically a preference optimization. You're comparing good versus bad and you're telling the model which is good and which is bad. And then you're doing some very simple SFT or low-rank adaptation, which basically means you're not changing the entire model. These models are 550 billion parameters, for example, not changing every single parameter. You're only changing a very certain slice of that particular model so that you are getting the response that you want. And that is the essence of what we were doing at NVIDIA. We are trying to capture the intelligence of 20 very sophisticated, very expert level supply chain planners at NVIDIA who are making very game changing, world changing decisions every single week.

### [11:24-12:39] NVIDIA supply, ecosystem sharing and security

[11:24] **Chad Wahlquist:** Yeah. Which I love this. When Joe was talking to Jeff, the infinite demand and everything that you can increase on throughput and supply is sold. Yeah. I mean, there is very few points in history where a company has that type of order book with that type of margin. And so anything that we can do to help them honestly then helps everybody in the economy because everything is banking on NVIDIA and the throughput. And it's such a critical point.

[11:24] **Sid Singh:** Yeah. And NVIDIA sitting right in the middle, having the visibility across both south of NVIDIA and north of NVIDIA, will only help NVIDIA make better decisions for the entire ecosystem. Which I think is an important point about what we do at Palantir too, is how do we enable that marketplace, that sharing.

[12:01] **Chad Wahlquist:** Exactly. And Jeff hit on that many times about the transparency and the ability to bring all that together. I think that's the cool part, is the Ontology and what we do in USG or Airbus or others. It's like actually I need to share data and maintain ownership and custody. But I want to enable my partners so that we all win together. Right. I think that's the bigger vision that we have. I think we heard from them too that the security team at NVIDIA, how excited they were about the level of control and oversight that they had to have the visibility across everything.

[12:39] **Sid Singh:** Exactly. Allowed them to move faster. I think that's one of the things people say, actually the security isn't just the afterthought when it's embedded in here. It actually allows you to move faster because now I'm not having this retroactive or this bolt-on or this other thing. It's like no, it's embedded across everything we're doing. And for places where we potentially don't have the solution, well, we'll bring four of our brightest product people to come in and build it for you live.

### [12:39-14:42] Model sizes, benchmark results and Champion Challenger

[12:39] **Chad Wahlquist:** As you're fine-tuning these models, there's a lot of different options. There's even the different sizes of Nemotron. I was wondering what did you guys learn as you were working across the problem set between Ultra and Lightning [?] and others? What did you learn?

[13:13] **Sid Singh:** Yeah, I think a lot of the learnings were things that we spoke about, in the sense that general intelligence is exactly that. It is general. It is not specific to NVIDIA. It's not specific to the problem that they're trying to solve. And we noticed through the benchmark that we made that Ultra actually was only performing to, I think, 50% and then Nano was 33%. And we actually trained NVIDIA's smallest model, which is Lightning 3.5b [?], and that achieved actually better performance than their biggest model, Ultra.

[13:44] **Chad Wahlquist:** Interesting. Why do you think that is?

[13:44] **Sid Singh:** Well, because we're baking in very specific knowledge from the supply chain planners into a model that is essentially ripe for fine-tuning. It's such a small model that you can actually train it on a couple GPUs, you can host it on a single GPU, which means that if you want to train it every single day you could. Or you train a bunch of variants of it and test them and benchmark them and pick them up. You could have Champion Challenger running every day on LLMs.

[14:00] **Chad Wahlquist:** That's actually pretty wild because you can take some of that deterministic modeling techniques of A-B testing, Champion Challenger, all this stuff and actually bring that to the LLM world, which really is generally not been realistic from the GPU constraints and everything else. But now that's pretty wild. Sid, thank you. Cheers.

[14:25] **Sid Singh:** Cheers.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Time the AIP Autopilot team took to show a product on site | three to four days (also "four days") | 00:59 |
| First week at any customer | Genesis Week: Ontology, data ingestion, permissioning, nouns and verbs | 01:34 |
| Day the workflow build began | day four or five | 03:11 |
| Parts in a Vera Rubin rack (as stated, attributed to Jeff) | 600,000 | 02:04 |
| NVIDIA product families named | Blackwell, Hopper, DGX | 02:04 |
| Example of traces to test cases | 100 traces, 30 excellent, 30 test cases, growing to 300 then 3,000 | 07:32 |
| Fine-tuning techniques | DPO, then SFT or low-rank adaptation | 10:11 |
| Model size example | 550 billion parameters | 10:51 |
| Expert planners whose judgment was captured | 20 supply chain planners | 10:51 |
| Benchmark result, Ultra | about 50% (speaker: "I think") | 13:13 |
| Benchmark result, Nano | 33% | 13:13 |
| Smallest model trained | Lightning 3.5b [?], outperformed Ultra | 13:13 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:23 | forward-to-plot engineer (x2) | forward deployed engineer | high | Forward Deployed Engineering is the topic; misheard |
| 00:23 | OG palanturians | OG Palantirians | high | Palantir employees; misheard |
| 00:59 | autopilot team | AIP Autopilot team | medium | Palantir product named in the talk; canonical name |
| 01:34 | name software | NeMo software | medium | NVIDIA NeMo suite incl. Data Designer, named in the same sentence |
| 03:11 | AIFD | AI FDE | high | Palantir product name |
| 03:11 | instead of a taskless you to get a PR to review | instead of a taskless you to get a PR to review [?] | low | Wording unclear; kept raw |
| 03:44 | four deployed engineers | forward deployed engineers | high | Context: FDE team |
| 04:17 | Nematron models, Kuopt, NIMS | Nemotron models, cuOpt, NIMs | high | NVIDIA product names (cuOpt medium) |
| 04:49 | Nematron; autopilot product | Nemotron; AIP Autopilot product | medium | NVIDIA and Palantir product names |
| 05:22 | Nematron | Nemotron | high | NVIDIA model family |
| 06:23 | AIp logs export | AIP logs export | high | Palantir AIP |
| 07:00 | benchmaking instead of benchmarking | benchmarking instead of benchmarking [?] | low | Phrase unclear; kept raw spelling fixed only |
| 09:07 | forward-of-blood engineers | forward deployed engineers | high | Misheard FDE |
| 10:11 | the video has helped us; in the particular video example | NVIDIA has helped us; in the particular NVIDIA example | high | Customer is NVIDIA; misheard |
| 10:11 | an oral | an oral [?] | low | Probably an LLM but not certain; kept raw |
| 10:51 | low rank adoption | low-rank adaptation | high | Technique name (LoRA) |
| 10:51 | in video; at video | at NVIDIA; at NVIDIA | high | Customer is NVIDIA; misheard |
| 12:01 | overset | oversight | medium | Context: control and visibility |
| 12:39 | NEMA Toronto | Nemotron | high | NVIDIA model family |
| 12:39 | Lightning | Lightning [?] | low | Model name unclear (compare Nano, Ultra); kept raw |
| 13:13 | Lightning 3.5b | Lightning 3.5b [?] | low | Model name unclear; kept raw |
| 13:44 | LM world | LLM world | medium | Context: LLMs in the same passage |
