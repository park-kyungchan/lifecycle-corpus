---
event: aipcon6
index: 5
video_id: uo6y_0DG29I
title: "AI-Driven Supply Chain Transformation | Heineken at AIPCon 6"
url: https://www.youtube.com/watch?v=uo6y_0DG29I
duration: 11:10
session_type: customer-talk
speakers:
  - name: Laurens van de Rotte
    role: Chief Operations Officer
products: [Palantir, Foundry]
organizations: [Heineken, Heineken USA, Palantir, Walmart]
summary: Laurens van de Rotte, Chief Operations Officer at Heineken USA, describes how Heineken moved from a Power BI based digital supply chain to Foundry-based algorithms built with Palantir engineers. A tiger team built in three months what previously took three years. He shows three algorithms (Abu for out-of-stock risk, Dr Dre for drayage and demurrage, and a smart shipping container swap) and explains how user-chosen names drive adoption. The next phase moves the proofs of concept into production.
keywords: [heineken, supply chain, proof of concept, foundry, algorithms, drayage, demurrage, out of stock, container swap, forecasting, adoption, tiger team]
source: palantir/raw/talks/aipcon6/aipcon6-05-uo6y_0DG29I.md
corrections: 26
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# AI-Driven Supply Chain Transformation | Heineken at AIPCon 6

## TL;DR
- Heineken USA imports 33,000 containers to nine warehouses and ships 66,000 trucks a year to 450 customers (00:43-01:20).
- A joint tiger team built in three months what took three years to build before (03:55).
- The "fast forward your supply chain" approach combines three weeks of outbound orders, ocean freight inbound data and inventory to see future imbalances (04:35-05:15).
- Three algorithms were shown: Abu (pulls orders forward to avoid out-of-stock), Dr Dre (picks containers early to avoid demurrage and detention), and a smart shipping algorithm that swaps cargo between bookings two days before loading (05:50-09:02).
- Users named the algorithms so that they own them and see them as a sidekick, not a threat (09:02).
- Customers report that Heineken availability over the last two years is better than most domestic producers (09:42).
- The next step is a second engagement with Palantir to move the proofs of concept into production (10:17).

## Outline
1. [00:05-01:20] Introduction and context
2. [01:20-03:55] Digital supply chain journey and its limits
3. [03:55-04:35] Partnership with Palantir
4. [04:35-05:50] Fast-forwarding the supply chain
5. [05:50-08:22] Algorithm examples: Abu and drayage
   5.1 [05:50-06:30] Abu: out-of-stock prevention
   5.2 [06:30-07:43] Dr Dre: drayage and demurrage
6. [08:22-09:02] Smart shipping and logistics
7. [09:02-10:17] Naming the algorithms and driving adoption
8. [10:17-11:10] Next steps and closing

## Transcript

### [00:05-01:20] Introduction and context

[00:05] **Laurens van de Rotte:** All right, guys, good morning. From blue to green, from Telecom to beer. Right, so let's talk beer. It's a little bit early, but when I... my name is Laurens van de Rotte, Chief Operations Officer. When I entered the room this morning, I thought, wait a minute, it's only been six months since I was actually in the audience. In those six months, actually it feels much longer, but in the six months, I didn't know before coming here what Palantir was. Six months ago somebody told me, a week before, gares [?] invited me to join this AIPCon in September 2024. Afterwards we signed an agreement, we did two proofs of concept, and guess what, we're presenting here now. So it could happen to you as well, because Palantir is

[00:43] **Laurens van de Rotte:** about speed. Moving on to our proof of concept. First of all, we did a commercial one, so we helped our team develop an application: what is the next best item to sell in 350,000 accounts, right? But we're not going to talk about that today, maybe another time. We're going to focus on supply chain, because that's what I do. I have a team managing an international supply chain, so we produce Heineken, those Eis Takata [?], beautiful brands, in Europe, Mexico, and some actually in the US. We import 33,000 containers to nine demand points, or nine warehouses, across the

### [01:20-03:55] Digital supply chain journey and its limits

[01:20] **Laurens van de Rotte:** country. We're shipping 66,000 trucks on an annual basis to 450 customers, and those distributors ship it to the Walmarts, the convenience stores, and the hotel, bars and restaurants. Our overall aim is to make sure that whenever you want to do this, that beautiful green bottle is there, right? That's our aim. Now, before we engaged with Palantir, we were already on a digital supply chain journey, because guess what, during COVID, many of you probably experienced that, it was a mess. We got breweries having to close, ports congested, trucks not showing up. But what we've been doing over the past three years, it's like anything in supply

[02:00] **Laurens van de Rotte:** chain, any disruption has a tendency to repeat itself. So why not solve the problem when we're in it, but then find a way to connect data in such a way that you can detect that similar problem earlier? Because if you detect the problem early, you don't go that deep in terms of mess. And secondly, the correction mechanisms, which are typically manual, of speeding up or slowing down in terms of over supply: how can we automate that? So we built a whole suite in Power BI, connecting the brewery, the warehouses, all of our customer data, so we know exactly every day how much they have on inventory,

[02:38] **Laurens van de Rotte:** how much they're selling. We started to track via ocean satellite tracking the vessels, to connect what containers are coming in. The big challenge there is to make sure that whatever is in our data, like a Heineken 12-pack at a customer, is something else, right? So how do you connect those? Because then the combination of data is not one plus one is two, but one plus one actually is five, right? Then we built some algorithms on top of it to be able to speed up or slow down. However, that came a little bit to an end, because connecting all this data, we wanted to add retail stores, it became too much. And also, the algorithms had to be started by humans, could not run all the

[03:19] **Laurens van de Rotte:** time, and you get hundreds of follow-up actions. Also, my previous peer presage [?] said that as well: you have to have the execution capacity to implement all those changes. So on a personal note, I love Formula One, so I always try to make a link with that. By the way, the races are starting again this weekend. But we had a great chassis of the car, but our engine was underpowered. So we went to Palantir because we wanted to have the best engine out there, in order to make this nice combination of the chassis with the engine. Now bear with me for the next slide

### [03:55-04:35] Partnership with Palantir

[03:55] **Laurens van de Rotte:** because I think, first of all, we thought we were getting a great engine, which we did, but we also got a great team to work with. So the Palantir engineers were super smart, great people to work with. We also had some good fun. Basically, beer and tech, it's a great combo, right? Obviously we were only drinking Heineken 0.0 while building, right? So it was not... it was like that. But the team really jelled well together. And that tiger team actually in three months built what took us three years to build before, right? So that gives a little bit of the magnitude of speed.

### [04:35-05:50] Fast-forwarding the supply chain

[04:35] **Laurens van de Rotte:** So bear with me on this slide, because actually this is the main message of my eight minutes: fast forward your supply chain using AI to solve tomorrow's problems before they happen. It sounds odd, but actually that's what we do now. Let me give you one example, and then we go through some real-life examples in the Foundry software. If you have a warehouse and you know for three weeks what orders are coming out, and you connect that with ocean freight data about what ship is coming in, and of course you know how much you have on inventory, you can basically, just like in a movie or on Netflix,

[05:15] **Laurens van de Rotte:** you can fast forward your supply chain three weeks, because you have three weeks of outbound data, three weeks of inbound. That means that you can see where the problems are going to happen. In the supply chain there's always imbalance, there's always a warehouse that has too much or too little of a product. But you can also do that at customer level, at port level, at brewery level, and we connected all of that. I'm going to show you three algorithms that we use. We have many more, but just to give you a flavor of it, it's going to be a little quick. So what you

### [05:50-08:22] Algorithm examples: Abu and drayage

[05:50] **Laurens van de Rotte:** see here is, let's say, the background, people love maps. So these are the maps, all the stores are in there, the warehouses are in there, you see the flows. We focus basically on the West Coast because we are here now. There's a potential future out of stock, so we have a new algorithm called Abu. I'll get to the name later. But Abu actually looks at whether a customer has ordered the product, and for example, because we have a lead time of three weeks, which is normal in the beer business, it has a risk of running out of stock while we are still having to execute the order. Abu is saying, you've got to pick up that product, in this case Heineken 0.0 sixpack, and automatically move the

[06:30] **Laurens van de Rotte:** delivery date earlier. Whereas normal supply chains run first in, first out, who places the order first, and we execute in that particular order, actually this algorithm helps us to pull something ahead of the pack, to bypass a few others, and make sure that actually the product is available at a the C [?], because in the end, remember what I said, when you want to do this, we need to have the beer there, right? So it's about deviation from a previous process. Let's move to our next one. The next example is about drayage. Drayage, for those not involved in the maritime industry, is actually

[07:07] **Laurens van de Rotte:** getting a container from a port to a warehouse. Now, if a vessel arrives, the containers are always stored in this stack. The first few days are for free, but after a few days you start paying a lot of penalties. So demurrage and detention is a big cost, so that's what we want to prevent. So typically the general process is the container that has been hanging out in a port for a long time will be picked first. We have a new algorithm called Dr Dre, and Dr Dre will pull it from... I mean, in this example it was the H, the M, you know, if you were looking at it, the M was just arriving, and we got

[07:43] **Laurens van de Rotte:** to pick it from the stack immediately. So again, an example of acceleration, putting something ahead of the pack. Now those two algorithms we were using before. However, with Palantir we can use them all the time, not dependent on human intervention. Also, we can scale executing all those deviations. Now, the last example, because I think I'm running a bit out of time, is smart shipping. So making beer will cost like three weeks. It takes you three weeks to brew the beer, maybe one second to package it, and then we need three to eight weeks to get it here, depending on where you are. New York is shorter, Seattle takes a bit longer to get there. Now what we do is we brew and

### [08:22-09:02] Smart shipping and logistics

[08:22] **Laurens van de Rotte:** produce on forecast. However, by the time that all the resources are arranged, materials, people, etc., and you're about to fill the bottle or the can, things will have changed, so all of these imbalances can have moved. So together with Palantir we developed an algorithm that can take, two days before the container is being loaded, whatever is produced, take an existing booking, and swap what goes where. So, an example that was in the background: we needed a Heineken 12-pack that was planned to go to Houston. That cargo we're going to put in a container going

[09:02] **Laurens van de Rotte:** to Seattle, because again, we see in the future where the problems are going to happen.

### [09:02-10:17] Naming the algorithms and driving adoption

[09:02] **Laurens van de Rotte:** Now, you had me talk about Abu, Dr Dre, Neptune. Those are creative names, and it's very important, because the users came up with those, because I want to make sure that whoever uses AI or algorithms owns the algorithm and doesn't see it as a threat. So now in our DCS, our daily control system, we talk about, oh, Dr Dre said this and is doing that. So you bet, you're adding a person to your team, a sidekick to the people, and empowering them. Secondly, I think it also has to be leader-led, so for me as head of operations, I'm probably one of the biggest users of our command center algorithms, etc., because if I adopt the change, I know my team will. And secondly, reward and recognition, super important. We have inside the Heineken group one of the best supply chains on many dimensions. Also, our customers are sharing with us that our availability for the last two years is better than most domestic producers, which is something I would never have imagined. So what's next? We're going to show a sneak peek under

### [10:17-11:10] Next steps and closing

[10:17] **Laurens van de Rotte:** the hood, that everything is in Foundry and all the algorithms are moving and doing things in order to actually speed up or slow down. We're going to a second stint with Palantir, where we're going to move all of this into production. So so far we're proof of concept, we're going to move into production, actually drive the benefit in the year where we actually implement it. So that's all next. And let me end by saying, I think Frank and I are head up digital [?], we're here, we'd love to talk to you. We would like you to challenge us, because we want to be the

[10:53] **Laurens van de Rotte:** best, and then we should be open to sharing what we have and make it better together with you. And last but not least, my final note is: fast forward your supply chain using AI to solve tomorrow's problems before they happen. Thank you very much.

## Key facts

| Fact | Value | Time |
|---|---|---|
| Containers imported per year | 33,000 | 00:43 |
| Demand points (warehouses) | 9 | 00:43 |
| Trucks shipped per year | 66,000 | 01:20 |
| Customers (distributors) | 450 | 01:20 |
| Accounts in the commercial proof of concept (next best item to sell) | 350,000 | 00:43 |
| Number of proofs of concept before the talk | 2 | 00:05 |
| Time to build with Palantir versus before | 3 months versus 3 years | 03:55 |
| Orders and inbound data window used to fast forward the supply chain | 3 weeks | 04:35 |
| Normal lead time in the beer business | 3 weeks | 05:50 |
| Brewing time | 3 weeks | 07:43 |
| Time to get beer to destination | 3 to 8 weeks | 07:43 |
| Container swap timing | 2 days before loading | 08:22 |
| Swap example | Heineken 12-pack planned for Houston moved to a container going to Seattle | 08:22 |
| Customer-reported availability over the last two years | Better than most domestic producers | 09:42 |
| Next phase | Second engagement with Palantir to move into production | 10:17 |

## Corrections log

| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| [00:05] | Lawrence vro | Laurens van de Rotte | high | Name given in the video description; ASR garbled it |
| [00:05] | p he | Palantir | high | Context: company name asked about six months earlier |
| [00:05] | gares | gares [?] | low | Unclear name of the person who invited the speaker; raw kept |
| [00:05] | Palante | Palantir | high | ASR variant of company name |
| [00:43] | hinin | Heineken | high | Speaker's company; brands produced |
| [00:43] | Eis Takata | Eis Takata [?] | low | Brand names unclear; raw kept |
| [02:00] | we be a whole Suite in powerbi | we built a whole suite in Power BI | medium | Verb garbled; product name Power BI |
| [02:38] | handen 12 pack | Heineken 12-pack | medium | Product of the speaker's company |
| [03:19] | presage | presage [?] | low | Unclear word for the previous speaker; raw kept |
| [03:19] | Palance here | Palantir | high | ASR variant of company name |
| [03:55] | P Engineers | Palantir engineers | high | Context: Palantir team co-building |
| [03:55] | H and zero | Heineken 0.0 | medium | Non-alcoholic product named in beer context |
| [04:35] | The Foundry software | the Foundry software | high | Product name Foundry |
| [05:50] | I hand 00 uh bottle uh sixpack | Heineken 0.0 sixpack | medium | Same product as earlier; ASR garbled |
| [06:30] | fiveo | first in, first out | medium | Order-of-placement logic described immediately after (FIFO) |
| [06:30] | a the C | a the C [?] | low | Unclear phrase; raw kept |
| [06:30] | drage | drayage | high | Defined in the next sentence as moving a container from port to warehouse |
| [07:07] | Dem merage | demurrage | high | Port storage penalties described |
| [07:43] | pante here / Palante | Palantir | high | ASR variant of company name |
| [08:22] | hen 12 pack | Heineken 12-pack | medium | Product of the speaker's company |
| [08:22] | pante here | Palantir | high | ASR variant of company name |
| [09:02] | Hing group | Heineken group | high | ASR variant of company name |
| [09:42] | peak sneak peek | sneak peek | high | Repeated word and ASR slip ("peek" misheard first as "peak") |
| [10:17] | palent here | Palantir | high | ASR variant of company name |
| [10:17] | head up digital | head up digital [?] | low | Role phrase unclear; raw kept |
| [10:53] | II | AI | high | Same closing phrase as earlier 'using AI' |
