---
event: devcon6
index: 24
video_id: quawnFQ0V-o
title: "Startup Fellowship 002: Balto Energy | DevCon 6"
url: https://www.youtube.com/watch?v=quawnFQ0V-o
duration: 7:30
session_type: startup-fellowship
speakers:
  - name: Frank Chen
    role: Co-founder and CTO, Balto Energy
products: [Foundry, Ontology]
organizations: [Balto Energy, Northern Pacific, Salesforce]
summary: Frank Chen presents Balto Energy, a vertical AI roll-up of home energy companies that acquires solar and battery contractors and rebuilt the company around Foundry and the Ontology in three months. He describes a single company context graph operationalized in Foundry, with production use cases such as campaign automation and sales-task agents, and two loops: a contractor loop that captures tacit knowledge, and a homeowner loop that builds physics-based digital twins to underwrite energy outcomes. He gives figures for acquisition multiples, campaign speed, hours saved and simulation scale, and closes with scaling plans including term sheets, a first priced round and tax-offset sales.
keywords: [home energy, roll-up, digital twin, ontology, context graph, solar, battery, tacit knowledge, building physics, ebitda, startup fellowship, agents]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-24-quawnFQ0V-o.md
corrections: 7
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Startup Fellowship 002: Balto Energy | DevCon 6

## TL;DR
- Balto is a vertical AI roll-up of home energy companies; it rebuilt itself around Foundry and Ontologies in the last three months.
- It acquires solar and battery contractors at 3.5x EBITDA and says the platform goes from 3.5x to over 8x EBITDA, while selling tax offsets as an ITC-qualified entity.
- Over 15 production use cases and over 500 submissions to the shared company context graph; eight key contributors had never written code before.
- Before Foundry a generic marketing campaign took 11 weeks to launch; today a campaign launches in less than a day (example: 38% open rate and 4% action rate).
- A context-capture loop prompts project managers after each step; the homeowner loop runs thousands of simulations per home with about 250 parameters and about 17,000 equipment scenarios.
- Balto has multiple term sheets out to contractors and is raising its first priced round.

## Outline
1. [00:00-00:43] Introduction and thesis
2. [00:43-01:32] Strategy and capital stack
   2.1 [01:13-01:32] Timeline with Northern Pacific
3. [01:32-02:39] Results so far
4. [02:39-03:36] How it works: one company, one context graph
5. [03:36-05:03] Contractor loop
   5.1 [03:36-04:24] Ontology overview and acquisition model
   5.2 [04:24-05:03] Context capture loop
6. [05:03-06:55] Homeowner loop and digital twins
7. [07:01-07:30] Scaling and thanks

## Transcript

### [00:00-00:43] Introduction and thesis

[00:00] **Announcer:** Please welcome co-founder and CTO at Balto Energy, Frank Chen.

[00:14] **Frank Chen:** Hi, I'm Frank. In the last three months, we've entirely rebuilt our company around Foundry and Ontologies. Balto is a vertical AI roll-up of home energy companies. People are different, context matters, things change.

[00:30] **Frank Chen:** Every contractor and every home is different. Balto creates digital twins of each. Each time, we use the Ontology to make the next digital twin easier and easier. First, let me tell you where we're going.

### [00:43-01:32] Strategy and capital stack

[00:43] **Frank Chen:** Balto acquires solar and battery contractors as the wedge into whole home electrification. As an ITC-qualified entity, we sell tax offsets to corporate buyers to subsidize deployments, a capital stack that self-funds further acquisitions, each margin accretive. The platform goes from 3.5x to over 8x EBITDA, while digital twins underwrite energy outcomes across a long-lived homeowner relationship that carries every future electrification upgrade. Next, I'll talk about what we've learned so far.

[01:13] **Frank Chen:** In March, Balto and Northern Pacific signed a term sheet for our first acquisition. In April, Balto joined a fellowship for the first build workshop. The very next week, Balto forward-deployed to Northern Pacific for a week-long build workshop. Classic Palantir. Today, we operate as one team.

### [01:32-02:39] Results so far

[01:32] **Frank Chen:** We have over 15 production use cases I know about, each compounding in business value and shaping our trajectory. We have over 500 submissions to our shared company context graph. The magic: eight key contributors never wrote code before. And of course, this company context graph deploys to Foundry as our operations layer. We are still so early.

[01:53] **Frank Chen:** We have line of sight to make 84% of our first opco's tasks AI-augmentable or automatable. Before Foundry, a generic marketing campaign took 11 weeks to launch. Today, a campaign launches in less than a day, and campaigns are highly customized to the person and context. An example is a 38% open rate and 4% action rate campaign.

[02:16] **Frank Chen:** Similarly, before Foundry, an exceptional salesman had a meticulous multi-data-silo task, performed over 300 times a year. Multiple agent loops today series [?] will save this person at least 250 hours. This type of AI enablement should lead to approximately a 50% reduction in cycle time, and subsequently working capital needs. How does this work?

### [02:39-03:36] How it works: one company, one context graph

[02:39] **Frank Chen:** One company, one context graph, operationalized in Foundry. The thesis is simple. Our entire company can operate like a code base. Every workflow ships two artifacts: the results, and the version improvement to the system that produced it. Again, we create two digital twins. This capture happens differently for contractors versus homes, but for both, we capture learnings into the Ontology, then operationalize the useful signals to make the next easier to build and create wins.

[03:09] **Frank Chen:** For each great contractor, we connect a multitude of source systems, capture decision traces and tacit knowledge through ESM [?], and shape the Ontology around their unique ways of working. For each homeowner network, we calibrate digital twins to individual usage patterns, bills, weather, and equipment, which then unlocks the ability to create an underwritable asset class. Let me show you what this looks like.

### [03:36-05:03] Contractor loop

[03:36] **Frank Chen:** Here's our current comprehensive view for relationships in the Ontology. This is useful to orient our team. Now, let's zoom in to a few use cases. I'll talk through some of the production loops, which are currently expert-human-gated on a single Ontology. This data flow is literally the lifeblood of our company. Let's start with contractor operations.

[03:59] **Frank Chen:** We acquire operating companies at 3.5x EBITDA. We build compounding value when businesses sell to us. We build loops to understand tacit knowledge that lives in people's heads so it doesn't walk out the door. This is the machine we built to close that gap, accruing value to operating companies, and because our companies are employee-owned, the crew that builds the knowledge owns a piece of the increase in value.

[04:24] **Frank Chen:** Let's go deeper on context learnings from our internal Ontology. The capture loop. When a PM finishes the step in Salesforce, a home visit, or a permit, a 30-second prompt fires right there. A lot of this capture happens by voice. It lands right here as a context capture object linked to the job and the person that captured it. This has happened 130- 23 [?] times since May. Here's one of them. This learning gets fed right back into these ops and sales meetings so frontline operators can use it in the coming week. We bring this back to the operating Ontology, and soon, we'll use just-in-time, adaptive interventions to change frontline behavior.

### [05:03-06:55] Homeowner loop and digital twins

[05:03] **Frank Chen:** Now, the homeowner. We build a digital twin of each customer's home because we underwrite energy outcomes. The value we promise comes from the interplay of solar, storage, and energy-using devices in the house. We start with public records, we add in what the customer tells us about their homes and their plans, then we layer in actual weather for that period, and then we calibrate against reality: what actual usage was and what their bill was. There are about 250 parameters in that, in our physics-based modeling, and decide that right [?], we run thousands of simulations per home to goal seek with building physics in mind. The discipline is matching equipment, weather, and usage, instead of getting to the right answer for the wrong reasons, the classic failure mode in building modeling. When that model is locked, we fan it into synthetic twins, about 17,000 equipment scenarios for a single home. We then collapse that down to a single system that fits what this customer actually wants. That's a homeowner's win. A system sized by physics for their home and their goals, not by a sales quote calculator.

[06:14] **Frank Chen:** And here's where it rhymes with field loops. Every calibration run lands in the Ontology with its gates, its flags, and its exit reasons. When a run misbehaves, we root cause it and the signature becomes an object in the graph. This one has fired on multiple homes. The system now recognizes it on-site. When we hit something we've never seen, an agent walks the graph, pulls from the building science literature, and proposes a diagnosis. A human checks the work and kicks off the next agent for the fix. Same shape twice. The contractors loop captures judgment; the homeowner loop captures physics.

### [07:01-07:30] Scaling and thanks

[07:01] **Frank Chen:** Next up is scaling. So, we have multiple term sheets out to contractors. We are growing our world-class team, raising our first priced round, and offering tax benefits to C corps.

[07:15] **Frank Chen:** I want to share a special thank you to our fellowship cohort and to the Palantir crew. Thank you so much. Onwards.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Time spent rebuilding company around Foundry | last three months | 00:14 |
| Acquisition multiple / platform multiple | 3.5x to over 8x EBITDA | 00:43 |
| First acquisition term sheet with Northern Pacific | March | 01:13 |
| Production use cases | over 15 | 01:32 |
| Submissions to company context graph | over 500 | 01:32 |
| Key contributors who never wrote code before | eight | 01:32 |
| First opco tasks AI-augmentable or automatable | 84% | 01:53 |
| Generic marketing campaign launch time before Foundry | 11 weeks; now less than a day | 01:53 |
| Example campaign performance | 38% open rate, 4% action rate | 01:53 |
| Salesperson task frequency / hours saved | over 300 times a year / at least 250 hours | 02:16 |
| Expected cycle-time reduction | approximately 50% | 02:16 |
| Context capture prompt length | 30 seconds | 04:24 |
| Context captures since May | "130- 23" as transcribed (unclear) | 04:24 |
| Physics model parameters per home | about 250 | 05:03 |
| Synthetic equipment scenarios for one home | about 17,000 | 05:03 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:30 | For each time | Each time | medium | Likely misheard or false start |
| 00:43 | 3.5X | 3.5x | high | Formatting |
| 02:16 | Multiple agent loops today series | Multiple agent loops today series [?] | low | Phrase is garbled in the ASR |
| 03:09 | ESM | ESM [?] | low | Acronym unclear; not expanded in the talk |
| 03:59 | We call We acquire operating companies at 3.5 x EBITDA | We acquire operating companies at 3.5x EBITDA | high | False start and overlap repeated across chunk boundary (03:50-03:59 text kept once) |
| 04:24 | 130- 23 times | 130- 23 [?] times | low | Number is ambiguous (possibly 123 or 1,023); not guessed |
| 05:03 | and decide that right | and decide that right [?] | low | Garbled phrase; meaning unclear |
