---
event: aipcon6
index: 3
video_id: EX1T2CEJzL4
title: "Enhancing Production Efficiency with MRPSpeed | L3Harris at AIPCon 6"
url: https://www.youtube.com/watch?v=EX1T2CEJzL4
duration: 9:01
session_type: customer-talk
speakers:
  - name: Jay Abendroth
    role: President of Integrated Vision Solutions Sector, L3Harris
products: [MRPSpeed]
organizations: [L3Harris, Palantir, Department of Defense]
summary: Jay Abendroth of L3Harris, the last speaker before lunch, describes how the company wants predictive, actionable tools rather than dashboards to modernize its operations. He shows two MRPSpeed scenarios. In the first, a low-revenue product is replaced by another that can be built from existing inventory. In the second, a delayed high-runner product is traced to a single missing part, the lens. He says the tool suggests actions such as expediting purchase orders or reworking parts, and that the aim is to act proactively and unlock inventory and cash.
keywords: [l3harris, mrpspeed, palantir, night vision goggles, manufacturing, inventory, mrp, bill of materials, supply chain, revenue, predictive, department of defense]
source: palantir/raw/talks/aipcon6/aipcon6-03-EX1T2CEJzL4.md
corrections: 15
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Enhancing Production Efficiency with MRPSpeed | L3Harris at AIPCon 6

## TL;DR
- L3Harris says it wanted predictive indicators and suggested actions from Palantir, not dashboards that tell it that it is in trouble.
- L3Harris makes night vision goggles and aiming and illumination products, and describes itself as a 20-some billion dollar corporation.
- In the first scenario, a low-revenue quarter on the ENVG-B is addressed by querying hundreds of millions of dollars of inventory to find what else can be built quickly.
- In the second scenario, a delayed high-runner product (50 to 60 a week) is traced to one missing part, the lens, instead of a large set of parts.
- MRPSpeed shows suggested actions, such as expediting purchase orders, stopping, or reworking existing housings, so decisions can be made proactively.

## Outline
1. [00:05-00:46] Introduction and context
2. [00:46-03:14] Modernizing DOD operations
   2.1 [00:46-01:56] Contractor growth, manual processes, and wanting predictives instead of dashboards
   2.2 [01:56-03:14] Speed versus waste, the trusted disruptor slogan, and L3Harris products
3. [03:14-04:30] Manufacturing operating system
4. [04:30-06:20] Proactive inventory management
   4.1 [04:30-05:44] Scenario one: low revenue on the ENVG-B
   4.2 [05:44-06:20] Scenario two: a high-runner product and missing parts
5. [06:20-07:31] Production bottleneck analysis
6. [07:31-09:01] Future outlook and summary

## Transcript
### [00:05-00:46] Introduction and context

[00:05] **Jay Abendroth:** Gotta wait for the band to stop there. So, hello everybody, thank you for having me. Just want you all to know that I am the anchor runner of this relay, so I am standing between you and lunchtime, so we'll keep it snappy. It also is good here to go last because I can talk about some things, but I can learn from a lot of my colleagues as well. I actually got to walk away with some pretty interesting thoughts as we move forward and grow our relationship. Most importantly, after PE [?] provided ice cream, I was going to provide night vision goggles to everybody, but I can't beat ice cream, so perhaps next year we'll be here and we'll get you those goggles. But I really do appreciate a little bit of time, and we'll get through this and get to lunch. So we are going to focus on the collaborative autonomy

### [00:46-03:14] Modernizing DOD operations

[00:46] **Jay Abendroth:** Excuse me, that's hard. It's scale. And so what does that mean? Department of Defense, a lot of contractors, they start with something small. They start with a product that works, and then it grows because they start to work with their customers and build requirements, and then they start to get to the next generation of what they want to build. When we go through that, we build cutting-edge stuff, and we still work with Excel and person to person. We might as well probably have a couple Campbell's Soup cans with some string working around the engineering offices. And so we really have a dichotomy between what we're telling our customers we're doing and the way we're acting. So oftentimes we talk to people in industry like Palantir and others, and we say, hey, help us, come to the new age, and a lot of them will pretty much give you some, you know, they'll listen to what you're saying and then they'll just parrot it back to you, give you some nice dashboards, etc. And so the thing that I really love working with Palantir about is it's not, I didn't really necessarily say what I wanted, I told them what I didn't want. I did not want a dashboard to tell me I was in trouble. I know when I'm in trouble. I wanted someone to give me some predictives and some ways to take a look at those indicators and get me not only technologically advanced but decisionally be able to be more agile and able to maximize costs and efficiencies. So we were talking about Formula One. Race weekend starts a couple hours, I think, down under, so this is apropos. Heidi Wood works for our corporation. Those don't know about a 20-some billion dollar corporation, got a lot of people. Heidi is in charge of enterprise transformation across our organization. And what you see there, I'm not going to read you the quote, but it's about speed, right? Everybody wants speed. That's how you get into the market, that's how you win. However, when you grow, if you only care about speed, you create an enormous amount of waste that's not efficient always. And so what we wanted to do was blend the two and be able to make sure that we were competitive but lean. Our corporate slogan is we want to be the trusted disruptor. We want to work with the government, DOD, and not only give them innovative solutions but talk about, you know, innovative ways to sell them those solutions. So actually, in a lot of regards, we're a lot like Palantir in that way. So what do we do? We have night vision goggles, so you think Call of Duty, you play with your kids, like, that's what we make. You see it in the movies, that's what we make, and more often than that, it's actually our product that you're seeing. We make aiming and illumination

### [03:14-04:30] Manufacturing operating system

[03:14] **Jay Abendroth:** products as well. So think again the movies, the red dot, that's what we make as well. And as we see in the world, lots of stuff is going on. Our job is not only to provide products, but we care about our mission, and we want to get our product to the people who need them quickly, and no one wants to hear, "Oh, we didn't get you something because our MRP system was down or wrong," right? It's just not acceptable. So we really want to make sure that we get this right. We have a growing demand, and you can see there that our ambition is, again, not dashboards. As we've grown, we had systems that worked for us then; we don't have systems that work for us later, and so that's important to us. We've got a bunch of databases. I didn't need an ERP MRP system. Not that those are bad, but those are five years of implementation just to find out you did it wrong, honestly. That's how that works. We're trying to take what we have and make it better, and I think that's a really important part of our Palantir relationships, because they've come in in just a short amount of time and made us better. I like the idea about taking our databases and building the pipes between and conditioning data in between, so we're going full Super Mario on it, right? The plumbers, Mario. We're going about the pipes and trying to make our data move more efficiently and get it to places

### [04:30-06:20] Proactive inventory management

[04:30] **Jay Abendroth:** where we can use it faster. So I've got a couple scenarios here, really simple. Red box, top left, we got a lot of products going along, and on this one product, ENVG-B, enhanced night vision goggle binocular, it's a mouthful, we're below, we're low on our revenue for a quarter. That's because these things go out in harm's way, they come back, and you have an issue in the field, you have to fix it. So from a business standpoint, I got to find out, we have many products, got to figure out how I rotate something else in, in a quarter or short term, to get it into my revenue and get the cash out, excuse me, product out the door, and that, get the cash in. Cash is fuel for our speed, and so, as you see, it was a pretty quick demo, you're welcome. But as you see it, it's really basically what we're talking about here is taking, much like I think Pete was saying, this is five people for a week and a half. And so not only is it a lot of people for a long amount of time, that week and a half, the answer's done, it doesn't matter. 13 weeks in a quarter, you just burned up one of those 13, and the data that you've come to is not actionable. So that's really what we're talking about again. It's not just speed, but it's efficiency with the data. So you're going to see, top left, green box, went from red to green. We got our revenue, and really what we're talking about is going and looking at our inventory and looking at what we can build, understanding that we have a deficiency in one area to deliver a product, saying how do we go query all of our stock, our database, hundreds of millions of dollars of inventory, how do we go look at that and see what we can build quickly. So the next part of this is talking about another product, so it's not just we have one, it's not working, we want to get to another. This is about, hey, we have one high runner product that we need to make sure we're getting out the door, and I need to know if there's one piece part on the BOM that we're missing or many, because I've got inventory coming

### [06:20-07:31] Production bottleneck analysis

[06:20] **Jay Abendroth:** in. We make 50 to 60 of these a week. You extrapolate that out, it's pretty high. Some of them, we make 120 of our PEQ-15s a day, so we're talking about very agile, very quick. And so in this demonstration, you're really going in and drilling down into why it is that a delivery is delayed. Is it a lot of parts or is it one? Because that gives you two things. It gives you, number one, where's the root cause, in this case the lens, how do you go talk to those suppliers and accelerate, you know, get expedited work orders, etc. But number two, you don't want all the rest of the BOM, you know, the other X number of thousand thousand of dollars coming in when you're sitting there waiting, because, again, that's locked capital that we need to unlock with this decision-making process. I will say, a little bit of a side note, it's kind of neat here, because you see the exploded view. What I'm excited about is not only trying to do this, you know, inventory unlocking and making the decisions there, there are tentacles that this can take in our business, because we can then start to drive our configuration management system in, and so we can actually get a lot smarter on the engineering side, and this is kind of the portal into doing that. So, okay, so we've understood

### [07:31-09:01] Future outlook and summary

[07:31] **Jay Abendroth:** that the lens is the issue. We can go into MRPSpeed and we can start to take a look at what the suggested actions are. Not just, hey, you got a problem, period, it's what can we do about it. You see there's a couple options on the left-hand side: expediting POs, you can stop, you can talk about rework, you know, you got some housings for something else, can you rework it into what you want, etc. And so again, when we talk about kind of going to green on the right-hand side, this is something that really we do, but it is always too late. It is always, you know, you're basically writing the story for what happened. We're trying to write the story for what's going to happen and be able to use this proactively to make sure that we're making the right decisions with the resources that are in our building and spending money and making sure that we're unlocking inventory, so that we can get the cash and meet our financial contributions. But again, I will stop, much like Tal [?] here. We have a lot of people we work with that are veterans and worked in the service, and so the why, the why we do it, is not hard to find. We're a for-profit company and all that kind of thing, but the why is not, is really hard, but the how you do it is what we're trying to get to, with the help of Palantir. So almost there. So together, I already really already did this chart, but together I'm excited about this opportunity. I think it's like-minded companies that are working together, and I'm excited about where it's going to go. So enjoy your lunch, everybody. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Size of L3Harris as described by the speaker | 20-some billion dollar corporation | 01:56 |
| ERP/MRP system implementation | Five years of implementation | 03:53 |
| Manual analysis effort in the example | Five people for a week and a half | 05:08 |
| Weeks in a quarter | 13 | 05:08 |
| Inventory queried | Hundreds of millions of dollars | 05:44 |
| High-runner production rate | 50 to 60 a week | 06:20 |
| PEQ-15 production rate | 120 a day for some | 06:20 |
| Root cause in the second scenario | The lens | 06:20 |
| Suggested actions in MRPSpeed | Expedite POs, stop, rework | 07:31 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:05 | PE | PE [?] | low | Unclear who is meant; raw wording kept |
| 01:21 | paler (x2) | Palantir | high | Company name, context of working with the vendor |
| 02:35 | paler | Palantir | high | Company name |
| 03:53 | paler | Palantir | high | Company name |
| 04:30 | envb enhanced night vision goggle by ocular | ENVG-B, enhanced night vision goggle binocular | medium | Product name; L3Harris night vision product |
| 05:08 | 13 weeks and a quarter | 13 weeks in a quarter | medium | 13 weeks per quarter stated in the same sentence |
| 05:44 | bomb | BOM | medium | Bill of materials; piece parts missing on a build |
| 06:20 | PEC 15s | PEQ-15s | medium | L3Harris aiming and illumination product; matches 'aiming and illumination' earlier |
| 06:20 | root cost | root cause | high | Context: diagnosing why a delivery is delayed |
| 06:20 | bomb | BOM | medium | Bill of materials, as above |
| 07:31 | MRP speed | MRPSpeed | high | Product name in the title and description |
| 07:31 | Expediting POS | expediting POs | medium | Purchase orders; suggested actions with suppliers |
| 08:10 | unlacing | unlocking | medium | Same sentence theme as 'unlock' and 'locked capital' earlier |
| 08:10 | tal | Tal [?] | low | Name not identifiable; raw wording kept |
| 08:10 | paler | Palantir | high | Company name |
