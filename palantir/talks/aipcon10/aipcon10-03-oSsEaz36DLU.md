---
event: aipcon10
index: 3
video_id: oSsEaz36DLU
title: "Agentic Supply Chain for Data Center Delivery | Nscale at AIPCon 10"
url: https://www.youtube.com/watch?v=oSsEaz36DLU
duration: 09:17
session_type: customer-talk
speakers:
  - name: Lauren Hurwitz
    role: Chief Digital and Information Officer of Nscale
  - name: Unknown speaker 1
products: [Palantir, Ontology]
organizations: [Nscale, Palantir, NVIDIA]
summary: Lauren Hurwitz of Nscale describes how the company builds AI data centers at large scale and uses Palantir with a shared Ontology to run its supply chain. She demonstrates Delivery 360, where an agent triages revised bills of materials, recommends purchase-order options and handles delayed shipments. She says decisions are codified into the Ontology so they compound, and that subject matter experts are encouraged to build on it. Nscale aims to bring 10 gigawatts of compute online faster with every build.
keywords: [nscale, ai factories, data center, supply chain, ontology, agents, bill of materials, delivery 360, procurement, long lead times, modular design, gpu compute]
source: palantir/raw/talks/aipcon10/aipcon10-03-oSsEaz36DLU.md
corrections: 5
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Agentic Supply Chain for Data Center Delivery | Nscale at AIPCon 10

## TL;DR
- Nscale designs, builds, owns and operates AI factories and is vertically integrated across campus, building, power, cooling, networking and GPU deployment.
- Nscale tracks tens of millions of components against thousands of purchase orders and a supplier base in the high hundreds across seven active sites.
- Its supply chain operating system, Delivery 360, is built on Palantir with a common Ontology shared by agents and humans.
- In the demo, an agent traverses the Ontology to split a revised bill of materials into auto-acceptable changes and changes needing engineer review, then proposes three purchase-order options.
- In the delivery demo, 13 shipments are in flight with a 92% on-time rate; a power supply module delayed by 12 days leads the agent to suggest an alternate supplier at a 42k premium.
- Nscale is pushing everyone to build on the Ontology and aims to bring 10 gigawatts of compute online.

## Outline
1. [00:00-01:07] Mission and scale
2. [01:07-02:49] Engineering challenges
   2.1 [01:07-01:43] Scale of components, purchase orders and suppliers
   2.2 [01:43-02:17] Fast-moving hardware and modular design
   2.3 [02:17-02:49] Long lead times and the standard industry answer
3. [02:49-06:12] AI-native supply chain
   3.1 [02:49-03:21] Common Ontology for agents and humans
   3.2 [03:21-04:31] Bill of materials workflow
   3.3 [04:31-06:12] Agent triage and purchase-order recommendations
4. [06:12-07:49] Delivery 360 dashboard
5. [07:49-09:17] Building an AI-native company

## Transcript
### [00:00-01:07] Mission and scale

[00:00] **Unknown speaker 1:** Please welcome Chief Digital and Information Officer of Nscale, Lauren Hurwitz.

[00:00] **Lauren Hurwitz:** Hi, good morning everyone. So great to be here. What a venue. So every demo you're going to see today will rely on one common resource, and that is a GPU that is running. And at Nscale, it is our mission to bring those GPUs online, and we're doing so at an unprecedented scale. We have 8 gigawatts in West Virginia, 1.2 in Texas, 400 megawatts in Portugal, and the list goes on. Every one of those numbers will attach to a cascade of delivery dates, and each one of those dates will require that we build correctly, in parallel, at speed, every single time. We were founded two years ago to meet this exact challenge. We design, build, own, and operate AI factories, and we're vertically integrated, which means we control the campus, the building, the power, the cooling, the networking

### [01:07-02:49] Engineering challenges

[01:07] **Lauren Hurwitz:** infrastructure, and the GPU deployment as a singular system. So why is this hard? What do we call Palantir? [?] First, scale. A data center is multiple buildings, a building is several halls, a hall is hundreds of racks, and each rack has roughly thousands of parts. Multiply across seven active sites, and you are tracking tens of millions of components against thousands of purchase orders, and a supplier base in the high hundreds. Second, the hardware is moving really fast. Every new chip generation comes with new power and cooling requirements. To address this, Nscale is pioneering modular design. This means that our halls are engineered to accept new chips, so when NVIDIA moves from Blackwell to Rubin to whatever comes after Rubin, we can accept the new generation without having to redesign the entire building around it. Finally, you have scarce components with really long lead times. Items like switchgear and transformers have to go into procurement before the final design is locked. So we're placing orders far in advance, knowing that specs will change, and when they do, those revisions cascade through the entire delivery chain. The industry's standard answer to this has been an old ERP, a lot of asset management software, a lot of project management software, and like an army of expeditors with an ungodly amount of spreadsheets. And so to me, the ambition that we have and our obsession with execution, we knew we had to do

### [02:49-06:12] AI-native supply chain

[02:49] **Lauren Hurwitz:** something very different. We had to leverage AI to build for AI. And actually, I have to tell you that before I joined Nscale, I spent nearly a decade at Palantir, building with some of the most complex organizations on earth. And it was a hugely informative experience, as you can imagine. And I came to Nscale knowing one thing above all else to be true, which is that for agents and humans to work together, to really work together, they need a common Ontology. So we started with the outcome, and we built backwards from there using Palantir. We started with our supply chain operating system, which we internally called Delivery 360. And I'm really pumped to show you the first two things that we built. Imagine I'm a solutions architect. My job is to manage everything that goes into building a data center, captured in a bill of materials. What the industry calls a bomb, there's a great name. You can think of it as a highly specific list of ingredients. And that list can change for any number of reasons, usually due to a customer request. And just to bring this to life, a minor tweak in a network design could mean you have to order 40,000 extra cables. So a revised bomb lands in my inbox. On the left, you can see that the agent is immediately getting to work on trying to understand this new bomb. These bombs are messy. They include thousands of lines. And it's a really great workflow for an agent, because the agent can traverse the Ontology, looking at things like SKUs and compatibility checks. It is not a raw text diff. So as you can see here, there are a bunch of changes. The agent is putting them into two piles. The first pile is based on everything the agent knows. What can we just automatically accept? And that pile saves me a load of time. The second pile are changes that an engineer like me has to review. And the example here, you can see there's a mismatch in this top of rack switch. So as an engineer, I can understand the implication of moving between this one switch and the other. I'm okay with this change. But I don't necessarily understand the implications of the switch on timelines and budget. The agent is one step ahead of me, looking through the Ontology, the purchase orders, and understanding the implications of moving from the old switch to the new one. It surfaces three recommendations for me. First, I can add this new switch to my existing order. Same supplier, same delivery date. It's going to cost me half a million dollars. So I tasked the agent to do some homework. I tell it to go figure out where I can put this old switch in inventory. Maybe I can use it at a different site. So it goes off and does some homework. Meanwhile, I'm looking at my other two options. I can amend my existing purchase order, take out the old switches, put in the new ones. I don't have to spend any extra money, but my delivery date gets pushed out by nine days. Third option, cancel the order entirely, put in a new order with a new supplier, but I have to take a risk on the delivery date. Probably won't meet my SLAs. Doesn't feel like a good option. While I've been thinking about this, the agent's doing homework. It comes back and it says, actually, I've consulted all the other build schedules and we can send this old switch to a different site. Great. Option one is clearly the best. I'm going with that one. Switch is handled, the order is placed,

### [06:12-07:49] Delivery 360 dashboard

[06:12] **Lauren Hurwitz:** and I can continue working through this inbox. That would have taken me five to ten times more time than it does now. And the real key thing here is that this decision gets codified into the Ontology. So that judgment call compounds into every future agent decision-making, meaning it gets surfaced to every single engineer in the company. But good orders don't mean anything if they don't arrive on time. And so our second use case was around delivery, and we used the same Ontology, the same foundation, and we built this other workflow in a fraction of the time. So what you see behind me is our delivery dashboard, and it helps understand and mitigate the impact of delayed deliveries. We have 13 shipment in flights and they're mapped against build schedules in real time, which is very cool. We have a 92% on-time rate, great, and one shipment at risk. In this case, a power supply module is delayed by 12 days. The agent has already traced the cascade and identified that a customer date will slip. Since the agent already knows the approved vendor list for the site, the performance history of those vendors as it relates to this particular part, as well as current supply chain disruptions and things like weather patterns, it suggests an alternate supplier. There's a cost premium of 42k. It's a trade I'm willing to accept because I know that if we do, I can get this back on track and I can deliver on time. The agent drafts the supplier communication and the Gantt has already updated on screen. And the next step here for us is actually to get the agent to draft the purchase requisition to send to the finance department,

### [07:49-09:17] Building an AI-native company

[07:49] **Lauren Hurwitz:** which engineers typically don't like doing. So that's a win. So these two workflows in Delivery 360 are what it looks like to build the operational core of your company AI natively. But the supply chain is just the starting point for us. We're taking the same approach and applying it to workforce planning, site operations, purchasing, and a number of other areas across the business. The thing that I'm really excited about and the thing that compounds this AI native approach is that we're pushing everyone at Nscale to be a builder. And so the compounding effect will come from subject matter experts building on top of the Ontology. And actually last week, one of our corp dev VPs shipped a really compelling use case that he calls the contract agent. And he's using the Ontology in a really creative way to solve a problem that only he knew existed. And that's the paradigm shift. The people who understand the problem space are going to be the people who build the solutions. And the wild thing about doing this at Nscale is that we are doing it from the beginning. We're not going to get to it later. We're not going to launch a transformation program. We are doing it from day one. So we use AI to build for AI. But in the end, it still comes down to your stellar people, just with the ceiling taken off of what they can do. And that is the company we're building. And it's how we're going to bring 10 gigawatts of compute power online, build after build, faster every time. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Nscale capacity in West Virginia | 8 gigawatts | 00:00 |
| Nscale capacity in Texas | 1.2 (units as stated: "1.2 in Texas") | 00:35 |
| Nscale capacity in Portugal | 400 megawatts | 00:35 |
| Company age | Founded two years ago | 00:35 |
| Active sites | Seven | 01:07 |
| Components tracked | Tens of millions | 01:07 |
| Purchase orders | Thousands | 01:07 |
| Supplier base | High hundreds | 01:07 |
| Extra cables from a minor network design tweak | 40,000 | 03:21 |
| Option 1 cost (add new switch to existing order) | Half a million dollars | 05:03 |
| Option 2 delivery impact (amend order) | Delivery pushed out by nine days | 05:36 |
| Time saved on the bill of materials inbox | Five to ten times less time | 06:12 |
| Shipments in flight | 13 | 06:42 |
| On-time rate | 92% | 06:42 |
| Delayed power supply module | Delayed by 12 days | 06:42 |
| Alternate supplier cost premium | 42k | 07:16 |
| Compute target | 10 gigawatts online | 08:54 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 01:07 | What do we call Palantir? | What do we call Palantir? [?] | low | Phrase does not fit context (likely a recognition error before "First, scale"); raw wording kept |
| 02:17 | switch gears | switchgear | high | Equipment item named alongside transformers |
| 02:49 | ontology | Ontology | high | Canonical Palantir term, capitalized throughout |
| 07:49 | N scale | Nscale | high | Company name |
| 08:20 | N scale | Nscale | high | Company name |
