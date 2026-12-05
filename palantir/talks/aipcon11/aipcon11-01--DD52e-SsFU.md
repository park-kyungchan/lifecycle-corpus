---
event: aipcon11
index: 1
video_id: -DD52e-SsFU
title: "Sippin' Sovereignty | Acrisure at AIPCon 11"
url: https://www.youtube.com/watch?v=-DD52e-SsFU
duration: 06:28
session_type: interview
speakers:
  - name: Chad Wahlquist
    role: Palantir
  - name: Benjamin Funk
    role: CTO and Chief AI Officer at Acrisure
products: [Palantir, Ontology]
organizations: [Palantir, Acrisure]
summary: Palantir's Chad Wahlquist interviews Benjamin Funk, CTO and Chief AI Officer at Acrisure, a company built through more than 1,000 acquisitions. Funk describes building on the Ontology from day zero with IT and tech teams, and an end-to-end light aircraft insurance placement project that took in unstructured data, enriched it and integrated with carrier partners. He describes an AI strategy of data visibility, actionability and an AI teammate, and a vision of optimizing outcomes for the client across the whole insurance chain. On sovereignty, he expects small, task-specific agents that need the same control plane as the data and the Ontology.
keywords: [acrisure, insurance brokerage, acquisitions, ontology, forward deployed engineering, aviation insurance, unstructured data, carrier integrations, ai teammate, agents, sovereignty, control plane, task-specific agents]
source: palantir/raw/talks/aipcon11/aipcon11-01--DD52e-SsFU.md
corrections: 5
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Sippin' Sovereignty | Acrisure at AIPCon 11

## TL;DR
- Benjamin Funk joined Acrisure as CTO and CAIO after 12 years at Palantir.
- Acrisure is a large M&A roll-up that has done a thousand acquisitions.
- Acrisure brought IT and tech teams into the Palantir engagement from day zero as part of the Ontology build.
- An end-to-end project for light aircraft insurance took unstructured data, extracted key information, enriched it with open source and internal data, and integrated with carrier partners; Funk says there are 15 or 20 big carriers in the US aviation space.
- Funk describes the strategy as bringing data visibility, actionability and an AI teammate to each persona, with agents grounded on the core semantic and intelligence layer.
- Funk expects small, well-tuned, task-specific agents that need the same control plane as the data and the Ontology.

## Outline
1. [00:00-01:27] Introduction and foundation
   1.1 [00:23-00:54] Funk's move from Palantir to Acrisure
   1.2 [00:54-01:27] A thousand acquisitions and first principles
2. [01:27-03:34] Ontology and project work
   2.1 [01:27-01:59] The Ontology as differentiator
   2.2 [01:59-02:59] End-to-end light aircraft insurance project
   2.3 [02:59-03:34] Surprises across the industry
3. [03:34-05:13] AI strategy and vision
   3.1 [03:34-04:07] Platform and strategy
   3.2 [04:07-05:13] Vision for the next year
4. [05:13-06:28] Sovereignty and agentic AI

## Transcript

### [00:00-01:27] Introduction and foundation

[00:23] **Chad Wahlquist:** Good to see you, Ben. Thank you for joining me. One Palantir forward deployed engineer to customer, and customer to forward deployed engineer back and forth. So what is it that you do now?

[00:23] **Benjamin Funk:** I've joined Acrisure. I joined as the CTO and CAIO. 12 years before I was at Palantir. So I lived the forward deployed engineering culture, DNA, lifestyle. A long time when you were helping as a forward deployed engineer. No customer has just this perfect landscape you walk into. It's dirty, it's ugly, it's years of things and acquisitions. Our org is a massive M&A wrap up. We've done a thousand acquisitions.

[00:54] **Chad Wahlquist:** A thousand acquisitions?

[00:54] **Benjamin Funk:** A thousand acquisitions.

[00:54] **Chad Wahlquist:** Holy cow.

[00:54] **Benjamin Funk:** I think a lot of other organizations at that scale, they often sort of attack this from the perspective of like, it is too sticky, it's too messy, it's too painful, let it lie. Often that becomes a question of like, not just what systems, but what data, what unstructured information, what documents, what processes, and how can we weave a set of core processes through the organization that are all same, same, same. You have to go to first principles and understand how we're doing the things we are. Doing that in the field, understanding the core motions of what the experts in each one of those positions do and really unwinding it.

### [01:27-03:34] Ontology and project work

[01:27] **Chad Wahlquist:** What is your take on the Ontology and the differentiator that enables some of this work?

[01:27] **Benjamin Funk:** I think what's maybe a little bit novel about the way that we've structured our Palantir engagement has been bringing the IT and the tech teams in very early on from day zero as part of that Ontology build. Having that Ontology be the basis of what we're building is inevitably a bit of a differentiator for us.

[01:27] **Chad Wahlquist:** So what use cases or what are you building out?

[01:27] **Benjamin Funk:** We build out a really robust sort of end-to-end structure on a project or a program that we built called Lefsi [?]. The idea was, could we create the scaffolding to be able to have end-to-end communications intake to bind to ensure a light aircraft? So planes that fly around.

[01:59] **Chad Wahlquist:** That's great. I'm getting my pilot's license.

[01:59] **Benjamin Funk:** Oh, cool. This is great. Okay, so. We can share your plane.

[01:59] **Chad Wahlquist:** Okay, cool.

[01:59] **Benjamin Funk:** In our world, almost every one of our brokerage needs requires us to take the client, take all the risk information, and then go find the market to place it. And in the aviation space, that's not as many carriers as you'd expect. There's 15 or 20 of them that are big players in the US. And so we built out the full end-to-end path of taking the unstructured data, extracting the key information we needed, enriching it with the right pieces of open source data and our own data, and then building the external integrations with all of those carrier partners. I think what is maybe nuanced about the insurance space is that it is so analog. You're not just looking for a maker and a taker. There's not just a buyer and seller. There is a marketplace. And that marketplace dictates whether insurance carriers want to bear the risk. So we evolved that piece of work on the Lefsi [?] example, where we managed to get that working and humming and embedded and core to our actual workflow over the first couple of months of working together.

[02:59] **Chad Wahlquist:** As you were doing this, what's one of the things you were surprised by?

[02:59] **Benjamin Funk:** I think one of the things that continues to surprise me is the consistent lack of, this is called aspiration, across the broader industry here. I think it's been tried many, many times to go conquer the one data model for them all or create one integration that everybody roots through as a way to communicate.

[03:34] **Chad Wahlquist:** It's the field of dreams, but no one shows up.

[03:34] **Benjamin Funk:** That's exactly right. Yes.

### [03:34-05:13] AI strategy and vision

[03:34] **Chad Wahlquist:** So the Oris AI [?], is that the platform and the strategy that you're working out here?

[03:34] **Benjamin Funk:** Yeah. So we've invested pretty heavily in the last five years in a broad strokes attempt to sort of level up in tech and data science. We're bringing data visibility to all of those personas. We're bringing actionability and intentionality and importantly, accountability in the moment of the core process that they're executing. And then third, we're giving them that AI teammate where naturally throughout the process, when it goes off the rails, you have to ask a question and you have to get an answer. And grounding those agents on top of the core semantic and intelligence layer gives you truth in the moment about what you need.

[04:07] **Chad Wahlquist:** So what are you most excited about over the next year? What's that big vision that you think is going to be a game changer?

[04:07] **Benjamin Funk:** It would be table stakes, in my opinion, to get to a place where we're no longer optimizing ourselves. I think the aspirational thing in a year or two is taking players in every one of those parts of the chain and asking the question, what would be most optimal for the client? Knowing everything that we can know about that risk as it goes all the way through the chain to the end. What's novel about it though, is that it hasn't been done. I think what's important about it is that every one of the players in that chain would say the same thing. They're providing a protection for a given risk that is for the benefit of the client. And the industry is a little bit different than financial services in that I think every one of those players are sort of in it together. They want to be resilient together. Everyone wants to win together. A big catastrophic event. Everyone suffers.

### [05:13-06:28] Sovereignty and agentic AI

[05:13] **Chad Wahlquist:** All right. I got one more question while I pour us some more wine. What's your take on sovereignty in the age of AI right now?

[05:13] **Benjamin Funk:** In today's paradigm, I think there are really robust frontier models that can do a lot of things. They do a lot of things really, really well. I think it goes a really long way for them to do really, really well. But I think the nuance is that they are in many ways quite open-ended. They're able to do generalist actions reasonably and in many ways extremely well. I think as time goes on, and especially over the next year, we are going to find it a really important investment in finding the right way to hyper-target those processes in the AORUS AI [?] chain in ways that allow us to have the models that are delivering the insight to be tailored very robustly to those individual tasks. You're going to have really small, in some cases, really well-tuned, really task-specific agents. You're going to need the same control plane that you needed for your data and for your Ontology as an extension into the agent space.

[05:47] **Chad Wahlquist:** Ben, thank you. From one forward to put into another.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Funk's role at Acrisure | CTO and CAIO | 00:23 |
| Funk's prior time at Palantir | 12 years | 00:23 |
| Acquisitions done by Acrisure | A thousand | 00:23 |
| Big aviation carriers in the US | 15 or 20 | 02:29 |
| Time to get the first project working and embedded | The first couple of months of working together | 02:59 |
| Investment period in tech and data science | The last five years | 03:34 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:23 | AcroSure | Acrisure | high | Company name in the video title and description |
| 01:27 | Lefsi | Lefsi [?] | low | Project name spelling uncertain; raw kept and flagged |
| 03:34 | data invisibility | data visibility | medium | Listed with actionability and accountability; "invisibility" is a recognition error |
| 03:34 | Oris AI | Oris AI [?] | low | Likely a mis-recognized Acrisure term; raw kept and flagged |
| 05:13 | AORUS AI | AORUS AI [?] | low | Likely a mis-recognized Acrisure term; raw kept and flagged |
