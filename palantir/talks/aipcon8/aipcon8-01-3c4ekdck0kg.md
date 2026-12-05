---
event: aipcon8
index: 1
video_id: 3c4ekdck0kg
title: "Unleashing Digital Potential with Next-Generation Telecom | Lumen at AIPCon 8"
url: https://www.youtube.com/watch?v=3c4ekdck0kg
duration: 14:17
session_type: customer-talk
speakers:
  - name: Dave Ward
    role: Chief Technology and Product Officer at Lumen
  - name: Unknown speaker 1
products: [Palantir, AIP, Ontology]
organizations: [Lumen, Palantir, CenturyLink, Level 3, Qwest, Savvis, tw telecom, WilTel]
summary: Dave Ward of Lumen explains why connectivity is a prerequisite for an AI strategy and how Lumen is building a fiber backbone and new network on-ramps for AI data centers and hyperscalers. He describes using Palantir to unify data silos and inventory systems from many acquisitions, using the Ontology and AIP to plan legacy equipment takeout, and automating technician dispatch and customer migration. He says the work covers understanding the network, the customers and the transformation journey.
keywords: [lumen, telecommunications, ai connectivity, fiber backbone, data centers, hyperscalers, legacy network, ontology, aip, workflow automation, inventory, network modernization]
source: palantir/raw/talks/aipcon8/aipcon8-01-3c4ekdck0kg.md
corrections: 19
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Unleashing Digital Potential with Next-Generation Telecom | Lumen at AIPCon 8

## TL;DR
- Lumen calls itself the trusted network for AI, and Dave Ward says connectivity for moving data to feed the platform and the LLMs is rarely discussed in AI strategy.
- Enterprise customers average about 36 different data sources; Lumen sees the same problem internally.
- Ward cites about 240 million square feet of US data centers today, growing to about a billion by the end of 2028, and $8.5 billion of recent contracts with hyperscalers and data centers.
- Lumen is moving from 100 gig to 400 gig, 800 gig and 1.6 terabit connectivity, and from a paper-driven, ticket-driven business to a digital experience.
- With Palantir, Lumen unified inventory and workflow data across acquisitions, used the Ontology to determine the order of operations for legacy takeout, and used AIP to predict cost and equipment takeout.
- Technician dispatch is now fully automated, with customers moved with zero packet loss.

## Outline
1. [00:00-00:39] Introduction and speaker handoff
2. [00:39-01:43] Connectivity for an AI strategy
3. [01:43-03:03] Data center growth and the AI backbone
4. [03:03-04:24] Enterprise services and the pace of change
5. [04:24-05:37] Scale and the new network
6. [05:37-06:58] The legacy telephone network
7. [06:58-08:58] Palantir partnership and legacy transformation
   7.1 [06:58-08:14] Lumen's acquisitions and data silos
   7.2 [08:14-08:58] Paper-driven workflows and the demo video
8. [08:58-10:44] Cost takeout, Ontology and AIP
9. [10:44-12:01] Flying the airplane and linking inventory to products
10. [12:01-13:19] Automation and the customer migration path
11. [13:19-14:17] Closing

## Transcript

### [00:00-00:39] Introduction and speaker handoff

[00:01] **Unknown speaker 1:** Please welcome Chief Technology and Product Officer at Lumen, Dave Ward.

[00:10] **Dave Ward:** Hey everyone, I am the last speaker before launch and my name is Dave Ward and, as you just heard, I'm the chief technology and product officer at Lumen. What that means, after we've peeked through the keyhole of so many industries, is that I'm going to show you what's going on in the world of telecommunications, Lumen as a service provider, and I admit I'm a bit flinger. I think about passing packets and photons

### [00:39-01:43] Connectivity for an AI strategy

[00:39] **Dave Ward:** there has to be somebody that does that. So that's me. So, Lumen, we call ourselves and refer to ourselves as the trusted network for AI. And what's really fascinating for me, thinking about the connectivity portion of what we heard this morning for an AI strategy: you obviously need to choose an AI partner. We're at a Palantir conference. We have something in common. Almost all the use cases were getting access to locked data and understanding the relationships of that data. So for an AI strategy, you need to choose an AI partner, you need to have a cloud strategy, but frequently what's not talked about at all is that connectivity and moving that data to feed the platform, to feed the LLMs. And on average, what we're seeing from our enterprise customers is on the order of 36 different data sources. Our company's no different. Your company's probably very similar. The data is locked on prem. The data is in data centers.

### [01:43-03:03] Data center growth and the AI backbone

[01:43] **Dave Ward:** The data is in hyperscalers. The data is in SaaS platforms. To unlock that data, you have to be able to connect it all together. And so the transformation going on in the service provider world is around, of course, this AI revolution. Many things that perhaps you've been reading in the industry are around the growth of data centers and the gigawatt data centers that are being built. As was said earlier today, for AI infrastructure you have to have the power infrastructure, you have to have the water, the real estate, and also you have to have the connectivity infrastructure. So to put it into perspective there, we have about 240 million square feet of data centers in the US today. By the end of 2028, we're going to have about a billion square feet of data center space. And so just the fundamental amount of money going into AI and going to these data centers leads me to describe one of our first businesses, which is the backbone business. Lumen has the largest amount of conduit, the largest amount of fiber in the lower 48. And we recently announced $8.5 billion of new contracts with hyperscalers and

### [03:03-04:24] Enterprise services and the pace of change

[03:03] **Dave Ward:** data centers to interconnect the new AI regions. And so we're focusing a lot of our business on building that backbone for AI. Also, we are an enterprise services company. And so, as I've heard in so many of the talks today, and what I'm going to show in my presentation in the examples, the fundamental question is how can enterprises join the AI economy? How can they get access to that data? How can they rebuild the telecommunication services that are necessary to transform their own companies, to be relevant and to take advantage of the AI economy? So we build metro fiber, intercity fiber, connection to data centers, connection to the hyperscalers. We're the largest, by means of traffic, internet service provider in America and the world in fact, and so bigger and better internet. But there's a couple things, just talking about history and the transformation. It took about 30 years to get from some of the early concepts of the internet to widely deployed about 25 years ago. It took about 15 years to get to cloud 1.0. And that's the cloud economy that we know today. But what I just mentioned is that with basically four times the amount of AI data centers being built in the next three years, it's a fundamentally different transformation speed that has to happen for all of us in this room and certainly for me in our company.

### [04:24-05:37] Scale and the new network

[04:24] **Dave Ward:** So cloud scale, and what I mean by scale, to really simplify this: it takes over a 100 gig link about a day to move a petabyte. Okay, that puts it in perspective. So therefore, feeding the data for LLMs is frequently talked about in exabytes. That's a thousand petabytes.

[05:00] **Dave Ward:** Unacceptable to use that level of speed. So, we're building a new network, as I just mentioned, and really bringing in new on-ramps to the cloud, new on-ramps to data centers, and moving from 100 gig to 400 gig to 800 gig to 1.6 terabit as a basic connectivity directly to enterprises and, of course, as new on-ramps and hyperscalers and data centers. So, that's the physical aspect of it. The next aspect is we're transforming the traditional telecommunications business, as we've heard from so many companies today, from being paper-driven to being a digital experience. I want to connect from X to Y. I want to hit a button. I want to go now, or I want to use APIs to get that done. And so that digital layer is a fundamental transformation of the customer experience that we want to bring into the market. What you can see in this map is what I deal with every day.

### [05:37-06:58] The legacy telephone network

[06:00] **Dave Ward:** And what I mean by that is a telephone network. Many folks know, they see the big windowless brick buildings in their metropolitan area. Telephone central offices that were built over the last 120 years or so, with every single copper line for every telephone brought to a central location. Perhaps there's some wiring centers, often tens if not hundreds in each metropolitan area. How do the copper lines, or the legacy network that was built over the last 30 years, be relevant in the AI economy? It's really not. We're a highly regulated industry. We have to handle 911 services. We're a critical infrastructure for the nation and for all of the industries here. So I'm working to transform not only my industry but enable enterprises to be able to transform their companies by changing the access technology and the speed that has been the foundation of how companies have gotten to where they are today.

### [06:58-08:58] Palantir partnership and legacy transformation

[06:58] **Dave Ward:** So that leads me to my first example. We partner deeply with Palantir because Lumen historically, although you may not necessarily recognize the name, you may recognize that we are an accumulation of acquisitions. You may know CenturyLink, Level 3, Qwest, Savvis, tw telecom, WilTel, etc. These all form the company that is Lumen. I've been there about a year and a half and was brought in not only to change the network architecture but to change the backend architecture, because as I arrived, like many companies here who are created through acquisition, nothing gets turned off, all the data silos exist, all the inventory systems exist, and it's that unlocking the data and forming a relationship that really is my first example of how we take out our legacy equipment and take out our legacy architecture. And to do that we needed to not only transform that network architecture but in particular transform the workflows in the

[08:14] **Dave Ward:** operational environment to get that done. It was driven by paper. You know, you see the people driving around in trucks and doing telecom work and things like that. Telecommunications was a completely ticket-driven industry. And so what I'm highlighting in this demo video was what it looks like in a metropolitan area for a central office and then the wiring centers around it and how the connectivity of enterprises is connected there. And so we needed to be able to go into those inventory systems, fully deconstruct customer line devices connected to which wiring center, and deploy

### [08:58-10:44] Cost takeout, Ontology and AIP

[08:58] **Dave Ward:** technicians to be able to take that equipment out and transform how that network is going to be built. Like a lot of enterprises here, that transformation, particularly of a physical-assets-based company like we are and so many that presented earlier than me, we actually have to transform the hardware. I mean, we're talking about the copper lines going down the poles. We're talking about the fiber in the ground. We're talking about those buildings and what's in them. And of course, like everyone in a transformation, we're setting targets for how much cost we can take out. And for me, the cost we want to take out is of the legacy equipment and the legacy systems and architecture that is, one, old, but two, preventing enterprises and customers from getting into the AI economy. So to do that we partnered with Palantir to deeply understand the inventory of our legacy network, deeply understand the workflows that our technicians have to follow and the activities they have to do to transform that piece, but also, using the Ontology, be able to understand which order of operations we can go through to transform our network and transform our

[10:12] **Dave Ward:** business. And so it was a very, very deep exercise across all the data silos, across all of the workflows, across all of the acquisitions we've made, to be able to pull this together. And so using the AI part of AIP, we were able to then have that operational optimization and be able to predict the cost takeout and equipment takeout that we could do over time and set our goals as a company for that transformation.

### [10:44-12:01] Flying the airplane and linking inventory to products

[10:44] **Dave Ward:** Additionally, as you can see from just how some of the data is organized, really what becomes critical for us in this journey is to transform the architecture, transform the experience, transform how our customers are connecting while we're still flying the airplane. And so that is a really big issue when you have to deliver things like 911 and also all the critical data that enterprises like in this room need to run their business. And so this has been incredibly successful for us. But to transform our product offerings and our enterprise customers to be relevant to the AI economy, we

[11:25] **Dave Ward:** had to link inventory to systems to buildings. But then also to what products have they consumed from us? What is that era of product? What is the new product that we would like to bring to market? How much money is that going to actually save the company by transforming? What's the revenue risk and revenue retention issues that we have around that? But then also, are they able to use the digital experience? Are they getting the speeds that they need? And how are we going to deliver that? So we were able to dissect down into the workflow and into our fiber and into our copper the capabilities of that

### [12:01-13:19] Automation and the customer migration path

[12:01] **Dave Ward:** inventory as we went. And so as we step forward, really what we're taking a look at is how we automate these workflows. And it's fully automated now for us to be able to dispatch technicians to be able to do this and to be able to have them move the customer with zero packet loss. But additionally, as we step forward, we can have the testing of the automation of the live circuit brought back into that automation flow. As we take a look at the next example, this is the one of how we've taken our physical inventory, matched the product inventory to customers, and

[12:41] **Dave Ward:** created a migration path for our customers and for our portfolio, of how fast we can move from traditional things like VPNs over traditional dedicated private lines and T1s, and these are some typical telecommunications products, to one in which we can create that fabric that is necessary to access 36 different data sources and to move along that product journey. So Palantir has been on both of these steps: one, on understanding our network; two, understanding our customers; and three, setting up our transformation journey that we can take our customers through and make sure that

### [13:19-14:17] Closing

[13:19] **Dave Ward:** they can take advantage of the other part of our business, that backbone business, which is building connectivity into the major AI data centers and hyperscalers. And so for a telecommunications company and a service provider, the most complex thing we can do is to change the way it was always done. Telecom's been around forever.

[13:47] **Dave Ward:** Service providers have been around for a very long time. And changing the foundation of our revenue source into the new model that we want to work towards and the new model that's being demanded from the market required extreme precision, extreme depth into our data, and the Palantir AI platform has fundamentally helped us achieve those goals. So, thank you very much.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Average enterprise data sources | About 36 | 01:18 |
| US data center space today | About 240 million square feet | 02:21 |
| US data center space by end of 2028 | About a billion square feet | 02:21 |
| New contracts with hyperscalers and data centers | $8.5 billion | 02:21 |
| Time from early internet concepts to wide deployment | About 30 years | 03:44 |
| Time to reach cloud 1.0 | About 15 years | 03:44 |
| AI data centers to be built in next three years | About four times the current amount | 03:44 |
| Time for a 100 gig link to move a petabyte | About a day | 04:24 |
| Link speed progression | 100 gig to 400 gig to 800 gig to 1.6 terabit | 05:00 |
| Age of central office network | Built over about 120 years | 06:00 |
| Ward's tenure at Lumen | About a year and a half | 07:35 |
| Customer migration outcome | Zero packet loss | 12:01 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:01 | lumin | Lumen | high | Company name per title and description |
| 00:01 | peaked through the keyhole | peeked through the keyhole | high | Homophone ASR error |
| 00:39 | AR partner | AI partner | high | Repeated correctly in the next sentence |
| 00:39 | palenture conference | Palantir conference | high | Palantir misrecognized |
| 00:39 | lock data | locked data | medium | Context: data locked in silos, as described later |
| 01:43 | SAS platforms | SaaS platforms | high | Acronym misrecognized |
| 03:03 | inner city fiber | intercity fiber | medium | Telecom term alongside metro fiber |
| 04:24 | pabyte / pabytes | petabyte / petabytes | high | Unit misrecognized |
| 05:00 | 1.6 terab | 1.6 terabit | medium | Truncated unit following 100/400/800 gig link speeds |
| 06:58 | Palunteer | Palantir | high | Company name misrecognized |
| 06:58 | Centry Link | CenturyLink | high | Company name |
| 06:58 | Quest | Qwest | high | Company name (acquired by CenturyLink) |
| 06:58 | Savis | Savvis | high | Company name |
| 06:58 | TWW Telecom | tw telecom | medium | Company name |
| 06:58 | Wiltel | WilTel | medium | Company name casing |
| 09:36 | Palunteer | Palantir | high | Company name misrecognized |
| 09:36 | ontology | Ontology | high | Canonical Palantir term casing |
| 12:41 | Palunteer | Palantir | high | Company name misrecognized |
| 13:47 | Palunteer AI platform | Palantir AI platform | high | Company name misrecognized |
