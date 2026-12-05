---
event: devcon6
index: 25
video_id: WmHu-sO42fk
title: "Startup Fellowship 002: Elmeeda | DevCon 6"
url: https://www.youtube.com/watch?v=WmHu-sO42fk
duration: 6:19
session_type: startup-fellowship
speakers:
  - name: Abdu Kholmatov
    role: Co-founder and CEO, Elmeeda
  - name: Tony
    role: Elmeeda's AI maintenance agent (voice demo)
products: [Foundry, Ontology]
organizations: [Elmeeda, Fyda Freightliner]
summary: Abdu Kholmatov presents Elmeeda, which builds a decision and execution layer for fleet maintenance. Its AI agent Tony reads engine and fleet data when a truck breaks down, chooses a repair shop, calls the driver and coordinates cargo handling. A live demo shows a DEF system fault on unit 3820 handled by phone. He states Tony cuts a decision that takes a human coordinator 30 to 40 minutes, grounds every decision in one Ontology on Foundry, and is live across 2,000 power units, with plans to extend to other heavy-asset industries.
keywords: [fleet maintenance, trucking, downtime, ai agent, ontology, telematics, repair coordination, voice agent, unplanned downtime, startup fellowship]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-25-WmHu-sO42fk.md
corrections: 3
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Startup Fellowship 002: Elmeeda | DevCon 6

## TL;DR
- Elmeeda builds the decision and execution layer for fleet maintenance; its agent is called Tony.
- Trucking alone loses more than $25 billion every year to unplanned downtime, per the speaker.
- In the demo, Tony reads data for unit 3820, picks Fyda Freightliner in Columbus, phones the driver and arranges a relief truck for the cargo.
- Every decision is grounded in one Ontology that maps trucks, parts, routes and breakdowns as connected objects, with anonymized cross-tenant learning.
- Elmeeda is live across 2,000 power units, ingesting 1.6 million data points a month and making more than 2,000 actions a week.
- The same Ontology approach is planned for municipal fleets, agriculture and construction equipment.

## Outline
1. [00:00-00:23] Introduction
2. [00:23-01:21] Problem and product
3. [01:21-04:09] Demo
   3.1 [01:21-02:08] Fleet view and shop selection
   3.2 [02:08-03:37] Tony's phone call to the driver
   3.3 [03:37-04:09] Workflow result
4. [04:13-05:27] Architecture and impact
5. [05:27-06:19] Team, expansion and closing

## Transcript

### [00:00-00:23] Introduction

[00:00] **Announcer:** Please welcome co-founder and CEO at Elmeeda, Abdu Kholmatov.

[00:14] **Abdu Kholmatov:** Hello everyone, my name is Abdu, co-founder and CEO of Elmeeda, and we're building the decision and execution layer for fleet maintenance.

### [00:23-01:21] Problem and product

[00:23] **Abdu Kholmatov:** We believe that in the next 10 years, the physical economy will go fully autonomous. The problem with that is that when equipment breaks down, like trucks, municipal fleets, construction, agricultural equipment, when it breaks down, the autonomy falls back on a human being to coordinate the repair and analyze the situation.

[00:46] **Abdu Kholmatov:** Trucking alone loses more than $25 billion every single year to unplanned downtime because when equipment breaks down, no one has the full picture in one place.

[00:57] **Abdu Kholmatov:** So we built Tony to address that specifically. When a breakdown happens, Tony reads the information from the engine of the truck, understands the cargo impact of the equipment and of the breakdown, and works on the repair workflow coordination right away.

### [01:21-04:09] Demo

[01:20] **Abdu Kholmatov:** Demo, please. Let me show you how Tony works.

[01:25] **Abdu Kholmatov:** Okay, so this is a live fleet. In this case, unit 3820 has a critical breakdown. What Tony does is it goes through the historical maintenance data of this unit, reads all the information that's available to it through the computer of the truck, and makes the best decision on where to route the truck, and what components are being affected right now. We can see all the data in fault codes, historical maintenance events, and costs through Tony all in one place and one Ontology.

[01:56] **Abdu Kholmatov:** In our case, Tony decided that Columbus, in this case Fyda Freightliner in Columbus, is the best shop to minimize the downtime and get the truck back on the road as quickly as possible. Once Tony selects the shop, it makes the next decision and the next action, which is calling the driver. In this case, it's going to be me.

[02:20] **Abdu Kholmatov:** Hello?

[02:22] **Tony:** Hey Abdu, this is Tony from Maintenance. You got a minute?

[02:25] **Abdu Kholmatov:** Yeah, what's up?

[02:28] **Tony:** One of our systems flagged unit 3820. There's a DEF system fault, pretty severe, needs to be addressed right away. Good news is, we've already got Fyda Freightliner in Columbus lined up, about 5 mi from you. Before we send you over there, anything else feeling off with the truck? Anything weird you're noticing?

[02:46] **Abdu Kholmatov:** Yeah, I saw the DEF warning light on, and just was just about to call you. You guys do know that I'm loaded, right? What's going to happen to my cargo?

[02:56] **Tony:** Yeah, we've got you covered on the load. A relief truck is being sent to the shop. Just park the trailer there before the truck goes into the bay, and we'll take care of the swap. You're all set on that end. Other than the DEF light, anything else going on with the truck, any other lights, sounds, anything?

[03:12] **Abdu Kholmatov:** No. Nope, can you send me the address of the shop?

[03:16] **Tony:** Absolutely. I'll text you the details now. It's Fyda Freightliner in Columbus, about 5 mi out. Just sent it. Check your messages. Head over there when you're ready, park the trailer, and the team will handle the rest. Anything else before I let you go?

[03:29] **Abdu Kholmatov:** Nope, thank you.

[03:32] **Tony:** All right, drive safe, Abdu. Take care.

[03:35] **Abdu Kholmatov:** Awesome.

[03:37] **Abdu Kholmatov:** And this is the most important part of the workflow. Tony analyzed the situation, read all the data, live and historical data that was available to it, through more than 10 different systems that every fleet uses, read the data from the computer of the engine, made the decision, booked the appointment with the shop, and then got the truck back on the road as quickly as possible. The same workflow would take a human coordinator at least 30 minutes just to get to the decision.

[04:09] **Abdu Kholmatov:** Can we go back to the slides, please?

### [04:13-05:27] Architecture and impact

[04:13] **Abdu Kholmatov:** And this is how Tony operates. Every single decision Tony makes is grounded in one Ontology. We map every single truck, part, route, and breakdown as connected objects in one Foundry across the fleets that we work with. We cross-reference data across the tenants in an anonymized way so Tony gets smarter and smarter every single day with every decision it makes.

[04:42] **Abdu Kholmatov:** So, before Tony, it would take a human maintenance coordinator 40 minutes just to get to the decision going through 10 different systems like telematics, maintenance platforms, OEM platforms. Every breakdown would start from scratch when a human coordinator manages the workflow. Tony gets smarter with every single decision it makes.

[05:12] **Abdu Kholmatov:** We're now live across 2,000 power units. We're ingesting 1.6 million data points every single month and making more than 2,000 actions every single week that have real outcomes in the real world.

### [05:27-06:19] Team, expansion and closing

[05:27] **Abdu Kholmatov:** I'm building it with Jay. He's been in the space for more than 8 years. We've been in the space of trucking software specifically. Combined, we have experience of more than 15 years in the industry. And access to Palantir and Foundry really amplifies our experience and the speed at which we execute.

[05:44] **Abdu Kholmatov:** And trucking is the first piece. Every single heavy asset that moves, like municipal fleets, agriculture, construction equipment, have the same maintenance issues and struggle with downtime every year and lose billions and billions of dollars. And we can apply the same Ontology concept to expand to those industries very quickly.

[06:06] **Abdu Kholmatov:** Palantir and Foundry and Elmeeda is how we go and take it. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Annual trucking loss to unplanned downtime | more than $25 billion | 00:46 |
| Human coordinator time to reach a decision | at least 30 minutes (03:37) and 40 minutes (04:42), inconsistent in the talk | 03:37 |
| Systems a coordinator goes through | 10 or more different systems | 03:37 |
| Distance to the shop in demo | about 5 mi | 02:28 |
| Live scale | 2,000 power units | 05:12 |
| Data ingested | 1.6 million data points per month | 05:12 |
| Actions taken | more than 2,000 per week | 05:12 |
| Co-founder Jay's experience / combined experience | more than 8 years / more than 15 years | 05:27 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:14 | Abdu | Abdu Kholmatov | high | Full name from the announcer introduction |
| 03:37 | at least 30 minutes | at least 30 minutes | medium | Kept as spoken; conflicts with 40 minutes at 04:42, flagged not resolved |
| 04:42 | 40 minute | 40 minutes | high | Plural; value inconsistent with 03:37, flagged in Key facts |
