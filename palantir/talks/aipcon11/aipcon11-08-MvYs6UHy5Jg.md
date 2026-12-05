---
event: aipcon11
index: 8
video_id: MvYs6UHy5Jg
title: "AI Sovereignty at Maverick Speed | L3Harris at AIPCon 11"
url: https://www.youtube.com/watch?v=MvYs6UHy5Jg
duration: 10:23
session_type: customer-talk
speakers:
  - name: Unknown speaker 1
  - name: Heidi Wood
    role: Vice president and chief digital and transformation officer, L3Harris
products: [Palantir, Foundry, Ontology]
organizations: [L3Harris, Palantir]
summary: Heidi Wood of L3Harris recounts how defense industry consolidation left the company with tech debt and slow manual processes. She describes an enterprise-wide unified data layer built on Palantir Foundry that connects 33 ERPs and 3.5 million data connections, and applications such as the sector control tower and the Program Digital Cockpit. She gives an example in which a circuit-board glass shortage that would have taken about three months and 30 people to trace was answered in 10 minutes. She closes with an experiment in which fine-tuned open-source models beat frontier models in under 48 hours at 95% lower cost, framing this as AI sovereignty.
keywords: [l3harris, defense industry, maverick speed, unified data layer, enterprise digital ecosystem, sector control tower, program digital cockpit, supply chain, ai sovereignty, fine-tuned open-source models, ontology, data as asset]
source: palantir/raw/talks/aipcon11/aipcon11-08-MvYs6UHy5Jg.md
corrections: 7
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# AI Sovereignty at Maverick Speed | L3Harris at AIPCon 11

## TL;DR
- L3Harris is the sixth largest US defense company and the product of more than 150 acquisitions, which left it with tech debt and slow, manual processes.
- Using Palantir, L3Harris built an enterprise-wide unified data layer (UDL) pulling together 33 ERPs, with 3.5 million data connections and more than 5,000 scheduled data feeds flowing into Foundry.
- The Program Digital Cockpit (PDC) produced an MVP in 12 weeks and harmonizes scheduling, materials and labor across thousands of programs.
- Identifying every program using a glass-constrained circuit-board part took 10 minutes, where it would normally take about 30 people up to three months.
- Fine-tuned open-source models trained on L3Harris data outperformed frontier models on a country-of-origin workflow in less than 48 hours, at 95% lower cost.

## Outline
1. [00:04-01:57] The need for velocity
2. [01:57-03:16] Legacy and digital burdens
3. [03:16-05:13] Building a digital ecosystem
4. [05:13-07:12] Operational tools and speed
5. [07:12-08:27] Real-world application
6. [08:27-10:23] AI sovereignty and future

## Transcript
### [00:04-01:57] The need for velocity

[00:04] **Unknown speaker 1:** Please welcome vice president and chief digital and transformation officer of L3Harris, Heidi Wood.

[00:12] **Heidi Wood:** Good morning. A hundred years ago, Mavericks built this defense industry, and Mavericks are rebuilding it today. We all remember how industry turned on a dime during World War II. We produced over 35 bombers in 1944. We make eight a year today. A Ford plant in the Midwest was rolling off one B-24 bomber every 63 minutes. It was raw ingenuity born of necessity. When the Cold War ended, though, sadly, so did that

[00:46] innovative maverick spirit. A belief in a peace dividend and a wave of consolidation left us with a handful of risk-averse conglomerates. I had a front row seat as a Wall Street analyst, and practically overnight the entire industry went from pushing the technological envelope to stuffing money in the mattress. The reality of today's threat environment demands a return to those spirited roots. Not since the Great War have we seen this scale of global conflict. We've all seen the headlines of missile and munition shortages, planes that

[01:22] can't fly into harm's way, and meanwhile, the pace of technological advancement fueled by AI has no precedent. We know that speed is a weapon in warfare and in business. And our defense industry must prioritize velocity the way that we once did. And that's what we've been doing at L3Harris. And that's what I'm going to show you today. Just to familiarize you with my company, we are the sixth largest US defense company and the product of that consolidation wave. L3 and Harris together made more than 150 separate acquisitions. Our legacy companies earned

### [01:57-03:16] Legacy and digital burdens

[01:57] their Maverick stripes over the years. There's just a couple of quick examples for you. When the Allies had to quickly train pilots during World War II, we mass-produced the Link Trainer, the world's first flight simulator. When Neil Armstrong and Buzz Aldrin walked on the moon during Apollo 11, it was our technology that monitored their heart rates and our oxygen levels. And when US special forces captured Osama bin Laden, they were wearing our specially designed night vision goggles. In April, as Artemis had us all mesmerized, L3Harris was proud to have provided more than a hundred critical elements to that historic mission. We

[02:37] have been Mavericks. We know how amazing it feels, but we also know that when you combine 150 businesses, you can end up with a ton of tech debt, slow-moving, manual processes that are a drag on systems, and more importantly, our people. How can you create the future and innovate at pace when it takes weeks or months to collect data across numerous systems, get dozens of approvals, and create PowerPoint slides that might have a 100 pages, and some of the data might be out of date by the time it's done? It's exhausting. It's demotivating. And nothing kills the creative

### [03:16-05:13] Building a digital ecosystem

[03:16] maverick spirit faster than time-consuming manual processes and excessive bureaucracy. This industry has been burdened using human capital to move electrons. We've developed a radical breakthrough solution, and I'm going to show you a little bit about it today. Last year, we began architecting an enterprise-wide digital ecosystem, one that didn't just fix the problems of the past, but positions us to leapfrog into the future. We decided to take a bold, holistic approach to our digital architecture. Not just single-point solutions, but digitize the full enterprise.

[03:55] That's something that's never been done before. Using Palantir, we built an enterprise-wide unified data layer, pulling together 33 ERPs, hundreds of software systems, custom applications, and even spreadsheets. We now have 3.5 million data connections to help us architect for near real-time insights into what's happening across our company. The UDL is a single foundation from which we are building dozens of applications to help our teams and leaders see what's happening and collaborate on problem solving with the same source of truth. Today, more than 5,000 scheduled

[04:36] data feeds flow into Foundry to power our UDL. New data sources and apps are being added regularly. We are also training our internal teams so that they can design their own solutions from start to finish in this digital ecosystem. For the first time, we can have a common view across the businesses. We're able to gain real-time insights, collaborate, and problem solve without the drag of data collection, verification, and meetings just to try and reconcile the data. This empowers us to make faster decisions with greater agility, clarity, and confidence. As we dive into our

### [05:13-07:12] Operational tools and speed

[05:13] digital ecosystem, you can see the breadth of capabilities and applications available. Every application, every program, they all stem from this single foundation. This is our sector control tower, a tool that allows leadership to see how their business's operations and programs are running in real time. You can see the most recent performance and track record of different weapon systems with a click of a mouse, no scheduling, and awaiting a monthly review. Not only can we get ahead of surprises, we become more dynamic problem solvers, able to intercept issues earlier before they become harder to solve. We're also developing operational tools for our teams running programs

[05:55] which is our bread and butter. We'll start with PDC, program digital cockpit. We developed this capability rapidly by going into beast mode and produced an MVP in 12 weeks just to give you a sign of the power of what we're building. We have thousands of programs across our company, each with different teams working separately across emails, spreadsheets, PowerPoints, and individual tools they develop to address their particular needs. Consider product scheduling. Normally the schedule belongs to one team, but things can quickly get knocked off track

[06:32] since materials and labor belong to separate teams that don't always have the chance to talk to one another. This view harmonizes them together for the first time. If a material constraint shows up, that meant meetings, phone calls, emails, and time to confirm a problem, then work to decide the fix. With the PDC, the teams see it instantly and they can fix it proactively. We can delve down further, peel the onion back and simulate what happens if the timeline gets pushed out. What else moves? Do we need a plan B? How realistic is the schedule? We're not guessing or reacting. We're able to prepare for what's next using data-driven decision-making. Every time

### [07:12-08:27] Real-world application

[07:12] you click into one of these vectors, realize that it used to be PowerPoint decks, meetings, and conversations. Now it's all in one place with AI layered on top. What you're seeing here is a slice of our supply chain with a single program. But the data asset we built looks across the entire enterprise. I'm going to give you a story that just happened recently. We ran into an issue with a critical part, glass shortages for circuit boards, which are used across many of our programs. But demand from the data centers has created capacity constraints in the supply base and has put

[07:48] availability at risk. In the past, it would have been a huge challenge to identify every program that's using this part across the company. It would have normally involved maybe 30 people and might take as long as three months to get the data. This time, using our digital ecosystem, we had the answer in 10 minutes. You heard me right. What once can take 12 weeks took us less than a few clicks with a mouse. That's maverick speed. That's built into the daily operations of a 44,000 person company. That same foundation has let us reach into the next frontier of AI sovereignty.

### [08:27-10:23] AI sovereignty and future

[08:27] We believe American defense companies should not be a vassal for frontier AI labs, handing over our data and institutional knowledge, hoping to rent back the intelligence it creates. So, we recently ran an experiment. We have an AI workflow that helps us monitor a country of origin for all the parts that we receive. Previously, we've relied on frontier models, and they've worked fine. But when we fine-tuned open-source models trained on our own data, we were able to outperform the frontier models in less than 48 hours. The cost of our fine-tuned open-source model was

[09:03] 95% lower than the frontier models we were using. AI is a commodity. It's all about the data. We view our data as a corporate asset. It's our unique hard-earned knowledge. We generate over $23 billion in sales every year and we have decades of data. Our data is a massive competitive differentiator. Using our data in our own Ontology, in our own sovereign AI, that's next level discriminator. We own the model. We own the compute. We own the advantage. The digital

[09:42] ecosystem we're building at L3Harris doesn't just change how we work. It changes how the whole business operates down to the individual. When we free people from dull, labor-intensive work and we give them time to create and solve problems collaboratively using near real-time data, that doesn't just make us more productive. We become more energized, more confident, more maverick. A hundred years ago, Mavericks built this industry. At L3Harris, Mavericks are rebuilding it today. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Bombers produced in 1944 vs. today | Over 35 in 1944; eight a year today | 00:12 |
| Ford plant output | One B-24 bomber every 63 minutes | 00:12 |
| L3Harris rank among US defense companies | Sixth largest | 01:22 |
| Acquisitions behind L3 and Harris | More than 150 | 01:22 |
| ERPs unified in the UDL | 33 | 03:55 |
| Data connections | 3.5 million | 03:55 |
| Scheduled data feeds into Foundry | More than 5,000 | 03:55 |
| Program Digital Cockpit MVP | 12 weeks | 05:55 |
| Time to identify programs using the constrained part | 10 minutes, versus about 30 people and up to three months | 07:48 |
| L3Harris headcount | 44,000 | 07:48 |
| Fine-tuned open-source model vs. frontier models | Outperformed in less than 48 hours | 08:27 |
| Cost of fine-tuned open-source model | 95% lower than frontier models | 08:27 |
| Annual sales | Over $23 billion | 09:03 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:04 | 100red years | hundred years | high | Recognition split of "hundred" |
| 00:04 | L3 Harris | L3Harris | high | Company name as written in the title |
| 00:46 | a wall front row seat | a front row seat | medium | "wall" is a false start before "Wall Street"; removed |
| 03:55 | Some that's something that's never been done before | That's something that's never been done before | medium | Stray "Some" at the chunk boundary, read as a false start |
| 03:55 | Palunteer | Palantir | high | Company name; talk is a Palantir conference session |
| 08:27 | vassel | vassal | high | Misspelling |
| 09:03 | over$ 23 billion dollars | over $23 billion | high | Spoken "23 billion dollars"; the symbol and word duplicated |
