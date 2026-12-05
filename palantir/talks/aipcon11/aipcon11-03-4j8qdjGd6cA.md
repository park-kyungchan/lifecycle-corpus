---
event: aipcon11
index: 3
video_id: 4j8qdjGd6cA
title: "Sippin' Sovereignty | The Elmet Group at AIPCon 11"
url: https://www.youtube.com/watch?v=4j8qdjGd6cA
duration: 06:43
session_type: interview
speakers:
  - name: Chad Wahlquist
    role: Palantir (host)
  - name: Scott Knoll
    role: Executive Vice President and Corporate Strategy Director, The Elmet Group
  - name: Unknown speaker 1
products: [Palantir, AI FDE]
organizations: [The Elmet Group, Department of War, Department of Energy]
summary: Palantir's Chad Wahlquist interviews Scott Knoll of The Elmet Group, the last US producer of pure tungsten and molybdenum materials and components. Knoll describes the company's history and products, and how a small Palantir team rolled out 10 applications across two divisions within about two months of a contract signing. He covers supply chain, purchasing, costing and scheduling use cases, the need for CMMC and NIST compliant security, and his own use of AI FDE to build a quote-closing model from CRM data.
keywords: [tungsten, molybdenum, elmet, defense, supply chain, scheduling, costing, cmmc, nist, erp, crm, ai fde, department of war, warp speed]
source: palantir/raw/talks/aipcon11/aipcon11-03-4j8qdjGd6cA.md
corrections: 6
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Sippin' Sovereignty | The Elmet Group at AIPCon 11

## TL;DR
- The Elmet Group, based in Maine, describes itself as the last US producer of pure tungsten and pure molybdenum material, products and components; it was founded in 1929.
- Elmet reached out to Palantir in late May or early June, signed a contract within two weeks, and a team of four engineers arrived in mid-June.
- Within about two months Palantir rolled out 10 applications across Elmet's two divisions, covering supply chain, purchasing, costing, and scheduling.
- Elmet supports more than 125 defense programs and roughly 90 Department of Energy programs, and is part of the Warp Speed program through the Department of War.
- Knoll says CMMC and NIST compliance is required and that other systems could not support it.
- Knoll, who is non-technical, used AI FDE in a sandbox to build machine learning algorithms rating how likely a quote is to close, from historic CRM data.

## Outline
1. [00:23-00:56] Cold open and introduction
2. [00:56-02:34] About The Elmet Group
3. [02:34-05:07] Implementing Palantir
   3.1 [02:34-03:35] Contract, team and first priorities
   3.2 [03:35-05:07] Programs served, costing, scheduling and orchestration
4. [05:07-05:41] Security and compliance
5. [05:41-06:43] Surprises, future growth and closing

## Transcript

### [00:23-00:56] Cold open and introduction

[00:23] **Unknown speaker 1:** We didn't believe the speed was possible. We did a CRM implementation last year that took us nine months to get data integration, and the Palantir team did this in two days. I think it took them two hours. And it was all CMMC compliant and the latest security. It was just incredible.

[00:23] **Chad Wahlquist:** Cheers. Thank you for joining me.

[00:23] **Scott Knoll:** Thank you for having us.

[00:23] **Chad Wahlquist:** You're very new to the Palantir ecosystem. Maybe you could give me a little intro about what you guys do.

[00:23] **Scott Knoll:** The Elmet Group is based out in Maine, and we're the last US producer of pure tungsten

### [00:56-02:34] About The Elmet Group

[00:56] **Scott Knoll:** and pure molybdenum material and products and components. It goes into everything, all industries. It's been around for roughly 100 years. It was founded in 1929. It was part of the Royal Dutch Phillips Group for most of its history, making light bulb filaments that we all grew up with.

[00:56] **Chad Wahlquist:** Interesting.

[00:56] **Scott Knoll:** And all light bulb filaments were made of tungsten with molybdenum as part of the process. But obviously, light bulbs are no longer made of tungsten and molybdenum, and we had to kind of recreate ourself. And so now we're trying to support all different industries. And what makes us unique is that over the last 15 years, most of the competition, most of the other companies that had these capabilities in the US, really over the last 20, 30 years, have gone away. There's really no one else in the US that's doing most of the things that we do. Other than actually owning the mines, our facilities in the US, we have three. We buy from the mines. We manage all of that. We convert oxide and raw material powder into pure tungsten, pure molybdenum. We alloy dope and create these special materials. And then we press and sinter and make ingots that's kind of like making pottery. And then we extrude and forge and swage and roll in these amazing pieces of equipment in Ohio, Michigan, and Maine to make plate and sheet and foil and fine wire thinner than a human hair and all the components that come out of that for all of these applications in defense and semiconductor and medical. I reached out to Palantir after reading some article about work you were doing

### [02:34-05:07] Implementing Palantir

[02:34] **Scott Knoll:** with the Department of War. In late May, early June, we had a conversation. It quickly escalated. We had a contract sign in two weeks.

[02:34] **Chad Wahlquist:** Wow.

[02:34] **Scott Knoll:** The most incredible team of four engineers came in mid-June. And now we have two divisions. And within the past two months, they've rolled out 10 applications across both divisions. It's being used across supply chain purchasing. It's just things you couldn't imagine. We kicked this off without a fixed scope of work.

[03:05] **Chad Wahlquist:** Many times we do, yeah.

[03:05] **Scott Knoll:** And the team from New York came up to Maine. And the talent of that team in working through with supply chain purchasing, the production managers, the general managers, working through what were the biggest priorities. And within that week had the top five priorities for both of our divisions, which was the roadmap that we launched. And they were delivering integrated data and apps within three, four weeks.

[03:35] **Chad Wahlquist:** Incredible.

[03:35] **Scott Knoll:** We're part of the Warp Speed program through the Department of War, which signifies how fast this has gone. Today we support more than 125 defense programs with roughly 90 Department of Energy programs, projects that we support as well. We're capital constrained. We're running legacy ERP systems. We need some way to compete globally. And so the Palantir products, I can't even keep track of all the applications that the team's building for our team. But it starts with really detailed costing, exploded bills of materials and understanding exactly where are we in being profitable delivering these value-added services. Scheduling, where is the sales order? How should it be scheduled? Where is a work ticket out on the floor at any given moment? Which machine is an assembly at? Scheduling where things should be at the right time. And all of this is coming together in real time to make us able to deliver more with the capacity we have without being late and missing all the other challenges.

[04:37] **Chad Wahlquist:** It comes back to like, you're really trying to orchestrate and globally optimize your environment here. It's like orchestrating the intelligence to make all this stuff happen in real time. And it's like, if you had enough people, you could potentially go to this. But this is now a systems level scale that you have to operate at.

### [05:07-05:41] Security and compliance

[05:07] **Scott Knoll:** The other interesting thing that we're facing is the whole CMMC, I think it's called, the regulatory IT NIST framework. And a lot of the other systems that we're looking for could not support CMMC and NIST. And so the ability of Palantir to have the security and the, I think they call it the bedrock and the highest level of the Gov security is absolutely required for us. It's not an option.

[05:07] **Chad Wahlquist:** You've got rapid pace development.

### [05:41-06:43] Surprises, future growth and closing

[05:41] **Chad Wahlquist:** You've got stuff, exciting stuff happening. What are some of the things that have surprised you the most?

[05:41] **Scott Knoll:** They shouldn't have given me access to the AI FDE. I'm non-technical, but they gave me my own little sandbox and I put all the CRM data into it. And I started building machine learning algorithms to rate how likely a quote would be to close based on all the historic data. I didn't do anything except ask some questions of the prompt, but they were like, you couldn't believe that we did this. So the ability for us to keep up with the growth with the existing ERP systems is really going to require something like this. And so eventually, as we grow, we're going to need new, larger ERP systems.

[06:15] **Chad Wahlquist:** Well, I appreciate you taking the time. Cheers to this.

[06:15] **Scott Knoll:** Yes.

[06:15] **Chad Wahlquist:** Enjoy the partnership.

[06:15] **Scott Knoll:** Thank you very much for having us.

## Key facts
| Fact | Value | Time |
|---|---|---|
| CRM data integration, prior implementation | Nine months | 00:23 |
| Palantir data integration time, as stated | Two days (perhaps two hours) | 00:23 |
| Elmet founding year | 1929 | 00:56 |
| Elmet facilities in the US | Three (Ohio, Michigan, Maine) | 01:29 |
| Time from first conversation to contract signing | About two weeks (late May or early June conversation) | 02:34 |
| Palantir engineering team size | Four engineers, arrived mid-June | 02:34 |
| Applications rolled out across both divisions | 10, within about two months | 02:34 |
| Time to first integrated data and apps | Three to four weeks | 03:35 |
| Defense programs supported | More than 125 | 03:35 |
| Department of Energy programs supported | Roughly 90 | 03:35 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:23 | CMCC | CMMC | medium | Cybersecurity Maturity Model Certification, referenced alongside NIST and security compliance |
| 00:56 | Elmit | Elmet | high | Company name per title and metadata |
| 00:56 | found in 1929 | founded in 1929 | high | Context is the company's origin date |
| 04:05 | exploded billing materials | exploded bills of materials | medium | Costing context; standard manufacturing term |
| 05:07 | CMCC | CMMC | medium | Same as 00:23; spoken alongside NIST framework |
| 05:41 | AIFD | AI FDE | high | Palantir product name AI FDE; context of sandbox use |
