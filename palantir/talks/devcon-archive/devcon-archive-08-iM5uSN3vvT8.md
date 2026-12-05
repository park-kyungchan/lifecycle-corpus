---
event: devcon-archive
index: 8
video_id: iM5uSN3vvT8
title: "Anduril: Ontology: Launchpad for Operations"
url: https://www.youtube.com/watch?v=iM5uSN3vvT8
duration: 9:47
session_type: customer-talk
speakers:
  - name: Callum McCann
    role: Analytics engineer at Anduril
products: [Foundry, Ontology, Warp Speed, Mercury, MRP Speed, Arsenal OS]
organizations: [Anduril, Palantir, dbt Labs]
summary: Callum McCann of Anduril describes how the company moved demand planning from a manual process to Mercury, a suite of planning tools built on the Foundry Ontology with demand events and demand scenarios. He demos editing demand events, validation, and upload to the ERP, then a simulation module built with Palantir on Warp Speed. MRP Speed runs material requirements planning in about 30 seconds versus two to four hours in the ERP, which he calls at least a 200x productivity increase. He closes on the network effects of a strong Ontology.
keywords: [anduril, foundry, ontology, demand planning, supply planning, mercury, warp speed, mrp speed, material requirements planning, erp, simulation, manufacturing, network effects]
source: palantir/raw/talks/devcon-archive/devcon-archive-08-iM5uSN3vvT8.md
corrections: 14
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Anduril: Ontology: Launchpad for Operations

## TL;DR
- Callum McCann is an analytics engineer at Anduril and has focused on the Foundry rollout for demand and supply planning for about a year.
- Anduril's manual demand planning took about one to two weeks and stopped meeting its needs as the company scaled.
- Mercury, the planning tool suite, models demand events (atomic unit) and demand scenarios (container) in the Foundry Ontology, with CRM data refreshed hourly.
- Demand plans are validated and uploaded directly into the ERP through an integration.
- With Palantir, Anduril built a simulation module on Warp Speed; MRP Speed runs in about 30 seconds versus two to four hours in the ERP.
- McCann calls the change at least a 200x increase in productivity and describes the Foundry Ontology as the most fully featured semantic layer on the market.

## Outline
1. [00:00-01:18] Introduction and who Anduril is
2. [01:18-02:34] The problem: manual demand planning
3. [02:34-03:50] Mercury and the Ontology
4. [03:50-05:44] Demo: the demand planning module
5. [05:44-07:02] Network effects of the Ontology and Warp Speed
6. [07:02-08:54] Demo: MRP Speed simulation
7. [08:54-09:47] Closing: real-time decision making

## Transcript
### [00:00-01:18] Introduction and who Anduril is

[00:00] **Callum McCann:** Hello everyone, my name is Callum McCann. I'm an analytics engineer at Anduril. I've spent the majority of my career in the data ecosystem, most recently at dbt Labs. I joined Anduril just about a year ago and have spent the last year focused on our rollout of Foundry, and more specifically on our usage of Foundry for demand and supply planning. So before I get into that though, some of you may not know who Anduril is or what we do. Anduril is a global defense technology company. Our mission is to transform National Security capabilities with advanced technology. We're differentiated by a couple of principles. First, software is at the core of everything we do. Two, the US and our allies will gain asymmetric advantage with affordable mass. And three, a new business model is critical to moving quickly. If you are curious about any of those and what those actually mean, please pull me aside later on in the conference. I'm more than happy to talk your ear off about them. But with that, let's dig into the actual problem statement. So I want to begin by saying hardware is very, very hard, and Anduril is a great example of why. I came from the software industry, so a lot of this has been learnings for me as well. Anduril is a highly complicated organization who deals in an environment of uncertainty and changing needs. For example, product needs can change based on evolving

### [01:18-02:34] The problem: manual demand planning

[01:18] **Callum McCann:** conditions around the world, or our supply chains might be impacted by global conflict, and that is to say nothing of how complicated those supply chains are in the first place. Sourcing all the components for world-class hardware is difficult regardless of industry. So let's start at the beginning of this problem and walk through the process. Let's start by building our demand signal. All hardware production needs an accurate picture of what you need to build in order to prepare for that: to get all your components, hire the right people, get the right facilities, and so on. At Anduril, when we first started, we were building our demand plans manually. At the time it was the right solution. We relied upon people's expertise, we didn't waste resources trying to automate things, and we could do it all very manually. However, it was a very painful process. The planners had to aggregate information across the company: growth information from our CRM, development information from our engineers, maintenance information from deployments. And then they had to consolidate all of this information into a specific format that could go into our ERP to drive supply processes. At the time, with fewer product lines than we have today, the entire process would take about one to two weeks and was an acceptable burden. As our company has scaled, we have more demand, it's a good problem to have,

### [02:34-03:50] Mercury and the Ontology

[02:34] **Callum McCann:** and we've reached higher levels of complexity. We reached the point where the manual processes weren't meeting our needs anymore, to say nothing of at-risk demand and, think, you know, the financial risk that we need to take on in order to procure that hardware. So it was at this point that we were first piloting Foundry, and we quickly realized we could use Foundry to help our planners quickly and accurately build their demand plan. So to solve these problems, we started developing a suite of planning tools that we called Mercury. The first part of this was probably familiar to most of you in this room: ingesting, transforming, modeling, all the Foundry Ontology [?]. Once we'd created the foundation for that though, with objects like items, inventory, bills and materials (I can talk your ear off about bills and materials), we spent time digging into the nuance of the demand workflow specifically and settled on the following Ontology. Demand events as the atomic unit. So this is a specific piece of hardware on a particular opportunity for a particular date. This date [?] is largely served from our CRM on an hourly refresh rate, along with a lot of nuance in that little line right there as well. And then demand scenario as a container of all of the demand events. This gives users the ability to

### [03:50-05:44] Demo: the demand planning module

[03:50] **Callum McCann:** create demand plans for each month, and different risk profiles. If we want to have a high-risk scenario, a low-risk scenario, they can do all of that. So now let's dig into a demo. We start on the demand planning module. Each row within this table represents a specific demand event tied to a demand scenario, in this instance the Devcon scenario that I've created with dummy data. So each of these two rows is some dummy data for a delivery that is coming up. Let's put ourselves in the shoes of our demand planners and say that something about this demand may be wrong. In this case we'd be able to edit all the critical properties, just in case the information is not up to date. So the item revision may have changed, this production line may have been moved to a new facility, or the quantity of the demand needs to be updated and changed based on customer feedback. Once we've finalized what we want to be included, we can create a draft upload. This runs through a number of validation checks and produces the output of what is actually going to be uploaded into the ERP. Right now you're going to see nothing on the screen because it's a demo, but in a real-life scenario you'd see a number of demandments [?] flagged for violations, be it improper item types, invalid dates, and so on and so forth. If any demand events don't pass our validations, you can click in and make those edits right then and there to fix whatever the issue is. As soon as we feel confident in our upload and all the tests have passed, we can upload our demand plan directly into our ERP through our integration. This upload then powers all of the supply planning processes, some of which I'll talk about later. But let's say you're a business line lead and you want to understand what exactly demand you're committed to. In order to understand this at the highest level, we can flip over to the demand plan overview tab. We built dashboarding presentation so you can understand what the current demand plan is broken down by business line. This module is used to lead reviews within the business line, get production line or get production leads [?], all on sort of the same page and ensure that everyone

### [05:44-07:02] Network effects of the Ontology and Warp Speed

[05:44] **Callum McCann:** understands what demand is. Not the most technically hard problem, but I'm sure everyone in this room can agree that getting 10 people aligned on something is actually a lot harder than expected. So now that we've gotten that alignment, we now get to take advantage of what I believe to be the greatest power of Foundry, which is the network effects of a strong data model. The benefit of the Foundry Ontology: once you've defined it for a critical process, the lift to build the next process is reduced. Each derivative use case is easier. And it was around this time, as we were finishing the first version of Mercury, that we decided to partner with Palantir together on Warp Speed, their manufacturing operating system. Together we've built out a simulation module that takes in the demand that we have defined in Mercury and quickly runs through a material requirements planning algorithm. For those of you who aren't familiar, what this is, is a process that traverses the entire bill of materials for every single piece of demand and determines what you need to build, what you need to purchase, and at what time in order to meet that demand. In our ERP today this process takes about two hours, two to four hours actually, and requires managing state in two different locations, both at the ERP and in Foundry. Additionally, it abstracts away from all the individual pieces of

### [07:02-08:54] Demo: MRP Speed simulation

[07:02] **Callum McCann:** demand to just say, hey, we need 10 of this unit instead of we need five for customer A and five for customer B. In MRP Speed, the name of Foundry's simulation engine, this takes about 30 seconds and ties together every single output to a specific piece of demand. So we begin by selecting our Devcon scenario, and then we select a supply scenario. This second scenario allows us to simulate changes to the supply position and then save them across different runs. Once we hit the run button, you obviously see that it completes very quickly, but that's only because there's only two demand events. Upon completion we can see a high-level picture of all of our demand and how well we're able to meet these inputs. In this example you can see that there is the quantity required of 50 and the quantity on time of 50. In reality this would never occur. You'd have thousands of distinct demand events and a varying range that you'd be able to meet. So let's say there was an event where you had some sort of complication. You'd then be able to click into violations. This is, again, empty in our example, but in a real-life use case you'd be able to see lead time violations, inventory stock violations, and shortages. Then we look at our planned orders. These are the outputs from MRP Speed that tell us what we need to meet. For example, this second row tells me that I need a work order for 100 units on November 24th in order to meet that top-level demand. But most importantly, you can click into it and see the exact demand that it ties to. So we can click into the allocations and say what is the top-level demand or the intermediate demand that this contributes to and unlocks. This is a huge unlock to our supply planners, because now they can understand exactly what things output to, how much revenue they might drive, and how they need to prioritize things. The biggest unlock here is from a workflow perspective. If you think about the change from two to four hours to 30 seconds, that is, bare minimum, a 200x increase in productivity

### [08:54-09:47] Closing: real-time decision making

[08:54] **Callum McCann:** and the ability to iterate through their workflows and be able to make decisions. So to close out, Foundry has helped Anduril take the next step into the realm of real-time decision making, and this isn't just about technology. It's how we use it to cut through complexity and stay several steps ahead in a very quick-moving industry. At the heart of all of this is the Foundry Ontology, which I believe is the most fully featured semantic layer on the market. Even beyond the network effects and the unified analytics and operations, the big unlock for us is that it takes all of the skill sets that we've been developing as data and analytics and software engineers through our entire career and allows us to unify that into one platform. So I urge you, as you reflect on today's talks, as you listen to everyone speak and you're thinking about your next project, to think big, because you may just be able to accomplish something that you didn't think was previously possible.

## Key facts
| Fact | Value | Time |
| --- | --- | --- |
| Speaker role | Analytics engineer at Anduril; previously at dbt Labs; joined about a year earlier | 00:00 |
| Anduril principles | Software at the core; asymmetric advantage with affordable mass; new business model | 00:00 |
| Manual demand planning cycle | About one to two weeks with fewer product lines | 01:56 |
| Planning tool suite | Mercury | 02:34 |
| Ontology objects | Items, inventory, bills of materials; demand event as atomic unit; demand scenario as container | 03:12 |
| Demand event data source | Largely served from the CRM on an hourly refresh rate | 03:12 |
| Partnership | Anduril and Palantir built a simulation module on Warp Speed, Palantir's manufacturing operating system | 05:44 |
| MRP in the ERP | About two to four hours | 06:23 |
| MRP Speed (Foundry simulation engine) | About 30 seconds | 07:02 |
| Demo example | Quantity required 50, quantity on time 50; work order for 100 units on November 24th | 07:39 |
| Productivity gain | At least 200x (two to four hours to 30 seconds) | 08:16 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
| --- | --- | --- | --- | --- |
| 00:00 | call mccan | Callum McCann | high | Speaker named in the video description as Callum McCann; ASR misspelling |
| 00:00 | andil (also andal, androll) | Anduril | high | Company named in title and description; recurring ASR misspelling (00:00, 00:39, 01:18, 01:56, 08:54) |
| 00:00 | DBT Labs | dbt Labs | high | Company name styling |
| 03:12 | Dem events | Demand events | high | Defined in the next sentence as the atomic unit of demand |
| 03:12 | Foundry ontology | Foundry Ontology | high | Palantir term, canonical casing |
| 03:12 | modeling All The Foundry ontology | modeling, all the Foundry Ontology [?] | low | Phrase unclear in the captions; raw wording kept |
| 03:12 | this date is largely served from our CRM | this date [?] is largely served from our CRM | low | Possibly 'data'; not certain, raw wording kept |
| 04:28 | demandments | demandments [?] | low | Possibly 'demand events'; not certain, raw wording kept |
| 05:05 | get production line or get production leads | get production line or get production leads [?] | low | Wording unclear in the captions; raw wording kept |
| 05:44 | paler | Palantir | high | Company name misheard |
| 05:44 | warp speed | Warp Speed | high | Palantir manufacturing operating system; capitalized as in the video description |
| 05:44 | material require material requirements planning | material requirements planning | high | Stutter |
| 07:02 | MRP speed | MRP Speed | medium | Spoken as the name of Foundry's simulation engine; capitalized as a product name |
| 08:54 | andril/androll | Anduril | high | See row 2 |
