---
event: sovereignty-bootcamp
index: 2
video_id: aArqZSz6t10
title: "McCarthy at Palantir Sovereignty Bootcamp | August 2026"
url: https://www.youtube.com/watch?v=aArqZSz6t10
duration: 09:39
session_type: customer-talk
speakers:
  - name: Rico Bertucci
    role: Leads the AI program for McCarthy Building Companies
products: [AIP Evolve, Ontology, Foundry, Nemotron, Gemma]
organizations: [McCarthy Building Companies, Palantir, Mayo Clinic, NVIDIA, Procore]
summary: Rico Bertucci of McCarthy Building Companies explains why McCarthy partnered with Palantir, citing zero data retention, model agnosticism and aligned incentives. He describes a renewable energy layout design product that cut design timelines from months to weeks and was optimized with AIP Evolve to reduce usage costs. He then presents a project operations mission control product with MCC1, a fine-tuned Nemotron model trained on more than 100,000 RFIs to predict cost and schedule impacts. The product is rolling out to thousands of construction professionals, with every decision logged to improve later recommendations.
keywords: [mccarthy, construction, ai sovereignty, zero data retention, model agnostic, renewable energy, aip evolve, fine-tuning, nemotron, rfi, mission control, human in the loop, ontology, flywheel]
source: palantir/raw/talks/sovereignty-bootcamp/sovereignty-bootcamp-02-aArqZSz6t10.md
corrections: 7
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# McCarthy at Palantir Sovereignty Bootcamp | August 2026

## TL;DR
- McCarthy Building Companies is a 100% employee-owned construction company, and Rico leads its AI program.
- McCarthy chose Palantir after learning about zero data retention and model agnosticism, and because Palantir's incentives aligned with protecting McCarthy's talent as its moat.
- A renewable energy layout design product compressed the timeline from months to weeks, so multiple scenarios can be reviewed at the end of week one.
- AIP Evolve and Palantir FDEs were used to optimize that product with lower weight models, delivering the same quality at significantly reduced usage.
- McCarthy fine-tuned open source models (Gemma, Llama and NVIDIA's Nemotron, which won out) on more than 100,000 RFIs to build MCC1, which predicts cost or schedule impacts.
- The mission control product is rolling out to thousands of construction professionals, and every decision and change is logged to improve later recommendations.

## Outline
1. [00:01-01:02] Introduction to McCarthy
2. [01:03-02:43] Strategic AI partnership
   2.1 [01:03-01:35] Learning and Organizational Development as a differentiator
   2.2 [01:36-02:43] Zero data retention, model agnosticism and partner incentives
3. [02:44-05:07] Renewable energy optimization
   3.1 [02:44-03:39] Layout design from months to weeks
   3.2 [03:40-05:07] Compute costs and optimization with AIP Evolve
4. [05:08-09:39] Project mission control
   4.1 [05:08-06:49] Fine-tuning open source models on RFIs (MCC1)
   4.2 [06:50-08:23] Product walkthrough
   4.3 [08:24-09:39] Rollout and feedback flywheel

## Transcript

### [00:01-01:02] Introduction to McCarthy

[00:01] **Rico Bertucci:** All right, hi everybody. So first and foremost, just want to say like super humbled and very excited to be on the same stage as a bunch of the visionary companies that are up here today, which is amazing. And also thank you to Palantir for indulging in one of my guilty pleasures, which is a captive audience and an open mic, twice in one quarter. So you guys are in for an adventure. So I'm Rico, I lead the AI program for McCarthy Building Companies. And for those folks that are not acquainted with McCarthy, we are a 100% employee-owned major construction company. We build some of the largest, most complicated and most challenging projects throughout the country. So a couple of projects, just for as an example, we have a $1.2 million [?] campus renewal project with Mayo Clinic in Phoenix. We're currently building the A stadium [?] and we have a handful of data centers that I'm not sure that I'm allowed to mention by name, so I probably won't. That's the type of work that we do.

### [01:03-02:43] Strategic AI partnership

[01:03] **Rico Bertucci:** And reflecting on the opportunity to talk about kind of our AI sovereignty journey, it really goes back for me to McCarthy's Learning and Organizational Development Program, which is a little bit weird, I get that, but bear with me and I'll tell you the story on how we ended up partnering with Palantir for this. So our L&D program is best in class, not just in our industry, but we are competing for kind of best in the US for how we train and educate our workforce. We truly believe that is a strategic differentiator for McCarthy, because at the end of the day, every single project team, we want our clients to feel like they get the A team. And so we have invested in that over decades. And when we started our AI journey, the opportunity to start applying AI and intelligence to go from just spreading knowledge intentionally to scaling knowledge with technology was like very, very alluring. The thing was, we really needed to look before we left, and we needed to learn a lot about how to responsibly bring AI, not only to our business, but to the rest of the industry, so that we didn't make a bunch of different mistakes. So we had to learn about zero data retention, we had to really understand the power of being model agnostic, and kind of most importantly, we needed to pick the right partner whose incentives aligned with us. And so at the end of the day, we found Palantir that were able to serve us all of those things, and many more. And we believed that they were committed to protecting McCarthy's moat, which is really our talent, as opposed to maybe a third party that I won't mention that could package up our competitive advantage and sell it to anybody else. So what we're gonna talk about today is a couple of different examples, a few vignettes. I had the privilege of being on stage at AIPCon, so we're gonna do one deep dive into the operations program that we put up on stage, and the other one is kind of a cool story because the earliest AI product that we worked with, with Palantir.

### [02:44-05:07] Renewable energy optimization

[02:44] **Rico Bertucci:** And so we worked with our renewable energy group, which is responsible for both design and construction, to rapidly increase the pace that we could crank out layout designs, especially at the conceptual level. So projects in that space are more than 1,000 acres, they are getting more complicated than ever before, we have the exact same amount of time to design it and to work with our clients. And typically they're broken up between a number of different parcels. And so we worked really early on with Palantir, did a bootcamp more than two years ago, to compress the timeline down from months to weeks, and be able to look at multiple scenarios at the end of week one, as opposed to value engineer, one scenario at the end of month two. So super exciting, but as all these products do, they continue to evolve. We had a number of different improvements that we built into this product. And at the end of the day, we were ingesting and embedding an enormous amount of documentation, basically, so tens of thousands of documents per week, which started to raise compute costs to a point that we were not super excited about. Up on the screen is actually our most recent effort with this product for our renewable energy group. And the best part was, we are able to sort of prototype and experiment at the frontier, which is what you can see with that spike, but then optimize for production. So we used a product from Palantir called AIP Evolve, and we worked with our great team of FDEs to optimize this for durability, so that we didn't have to shut it off because it was burning too much usage. So at the end of the day, as you can see at the bottom of that graph, we were able to take a number of different lower weight models, unplug and replug because we had the model liquidity, and then basically deliver the same level of quality at significantly reduced usage. For this, extending the usable life of the product and also keeping our renewable energy folks would like, help me down [?] if I took this thing away from them, so we had to figure out how to make it work, right?

### [05:08-09:39] Project mission control

[05:08] **Rico Bertucci:** The other example that we're gonna jump into is a little bit of an extension of Pulse. And so this is what was up on screen at AIPCon. So this is our one mission control for project operations. Kind of the problem statement is there's so much information flows through one of our job sites on any given day, and we wanna be able to separate signal from noise for all of our project team members. Now the cool part is this product is really, really good at real time. It takes advantage of 160 years of construction expertise to build business logic over real time data, and our different AI agents are able to traverse the Ontology to recommend actionable decisions. We also wanna take advantage of that 160 years of experience to be a little bit more predictive. And so we worked with our FDEs to fine tune a handful of open source models. We actually worked with Gemma, Llama, and NVIDIA's Nemotron. Nemotron won out, and we worked across more than 100,000 high, high quality requests for information, which are basically formal requests from a project stakeholder for clarification from McCarthy. That would likely lead to either a cost or schedule impact so many, many of our RFIs, many of our RFIs do have enough information really to be able to draw a real conclusion. And what it causes is our project team has to go and do an enormous amount of research to say is this really going to be an impact to my job? How do I need to respond to this? How urgent is this really? So MCC1 was the name that we picked. We didn't pick a fun name. But our fine tuned Nemotron was specifically focused on predicting cost or schedule impacts. So we're trying to drive towards cost and schedule certainty. What you see on the screen is the short list of RFIs that MCC1 identified for our project team to say, hey, these are ones that are in an area that is really important to our clients and you maybe need to dive a little bit deeper. So diving deeper into the product. On the left hand side, you have everything that was provided by the project stakeholder. So everything that we need to know that was just what was sent in. Down the middle channel is the draft document that was put together based on everything in our Ontology. So schedule data, our project management platform, the Procore, really everything that you need to pull together sort of an opinion on what a potential cost impact could be. And then on the right hand side, and this is the coolest part, is MCC1 is pulling historical examples of additional potential impacts because this is likely an incomplete RFI. So letting a human in the loop hand select and say, hey, because these criteria are present on this project side, I wanna add this in to the potential cost impact for the job. So our clients would love for us to be very, very far ahead and notify them as early as possible whenever we could have a scheduler cost impact. That's something that we are committed to do as well. And this is sort of a one stop shop for our project teams to be able to review and then action. And the last piece that you saw was actually push button send to the right stakeholders that were gonna be impacted. The most fun part of this is this is like just the beginning of the beginning. So this is like weeks, not months that this is in place. And right now we are rolling out to thousands of construction professionals recommendations on each piece of information that is accessible to them. Every single one of those decisions, every change from one of the recommendations is logged in our own system. And we can use those decisions in real time to sort of start the flywheel and action better recommendations or better decisions within the model on the next pass through. So very, very early days, really exciting to be working with Palantir to kind of push the frontier of what Foundry is able to do. And in doing things like this, we think like we're not only protecting our alpha, but we are compounding the potential for alpha on to the future. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| McCarthy ownership | 100% employee-owned | 00:01 |
| Renewable energy projects | More than 1,000 acres | 03:09 |
| Renewable energy design timeline | Compressed from months to weeks | 03:09 |
| Bootcamp with Palantir for the renewable energy product | More than two years ago | 03:09 |
| Documents ingested and embedded | Tens of thousands per week | 03:40 |
| Optimization product used | AIP Evolve | 04:10 |
| Experience behind the mission control business logic | 160 years of construction expertise | 05:13 |
| Models fine-tuned and benchmarked | Gemma, Llama, NVIDIA Nemotron (Nemotron won out) | 05:46 |
| Fine-tuning data | More than 100,000 high quality RFIs | 05:46 |
| Fine-tuned model name | MCC1 | 06:50 |
| Rollout | Thousands of construction professionals | 08:24 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:34 | $1.2 million | $1.2 million [?] | low | Figure looks implausible for a campus renewal project, but the correct number is not certain, so the raw value is kept and flagged. |
| 00:34 | the A stadium | the A stadium [?] | low | Stadium name is unclear in the recognition output; kept raw and flagged. |
| 04:41 | help me down | help me down [?] | low | Phrase appears garbled; correct wording is not certain, so it is kept raw and flagged. |
| 05:13 | AIP Con | AIPCon | high | Event name written as in the earlier mention (AIPCon). |
| 05:46 | Nematron | Nemotron | high | NVIDIA's model is Nemotron (two occurrences in this chunk). |
| 06:50 | ROIs | RFIs | high | Context defines the list as requests for information. |
| 06:50 | Nematron | Nemotron | high | NVIDIA's model is Nemotron. |
