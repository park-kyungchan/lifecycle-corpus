---
event: site-global
index: 1
video_id: 1D9vR07vTVI
title: "Dynamic 5G Connectivity | DISH + Palantir"
url: https://www.youtube.com/watch?v=1D9vR07vTVI
duration: 13:34
session_type: keynote
speakers:
  - name: Marc Rouanne
    role: Executive Vice President and Chief Network Officer, DISH wireless business
products: [Palantir, Foundry, Ontology]
organizations: [DISH, Palantir, T-Mobile, AT&T, Nokia, AWS, Azure, WhatsApp]
summary: Marc Rouanne of DISH argues that 5G was designed for machines and data rather than humans, and that legacy 4G-based telco networks are too complex and locked in to serve that need. He describes DISH's cloud-native nationwide 5G network and its edge cloud of thousands of data centers. He explains how enterprises should control their own policy, identity and data. He closes with exposing connectivity as simple APIs, together with Palantir, so developers can consume it like AWS or Azure services.
keywords: [5g, dish, connectivity as a service, cloud-native network, edge, machines, api, enterprise control, ontology, observability, roaming, sim cards, data]
source: palantir/raw/talks/site-global/site-global-01-1D9vR07vTVI.md
corrections: 5
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Dynamic 5G Connectivity | DISH + Palantir

## TL;DR
- DISH built a cloud-native 5G network that is now live nationwide as the fourth nationwide network in the US.
- The speaker says 5G was designed for machines and data, not for the speed of humans, and that selling it as a better smartphone does not work.
- DISH builds about 1000 sites per month, each site being a data center, which he describes as the largest edge cloud in the world.
- The speaker argues enterprises should control their own policy, traffic steering, identity management and data rather than the carrier.
- Roaming partnerships with T-Mobile and AT&T mean customers on the DISH network get the coverage of all of them.
- DISH and Palantir expose connectivity as simple APIs, illustrated with an emergency dispatcher connecting a drone or 4K camera to an ambulance.

## Outline
1. [00:00-01:25] The 5G paradigm shift
2. [01:25-03:42] 5G is for machines, not humans
   2.1 [02:14-03:42] Legacy 4G networks: the Nokia and WhatsApp example, and the COVID example
3. [03:42-05:41] Cloud-native connectivity
4. [05:41-07:27] Simplifying enterprise access
5. [07:27-09:54] Full enterprise control
   5.1 [08:36-09:54] What DISH built for itself: edge cloud and connected observability
6. [09:54-13:34] API-driven consumption
   6.1 [10:17-11:50] Emergency dispatcher use case

## Transcript

### [00:00-01:25] The 5G paradigm shift

[00:04] **Marc Rouanne:** Hello everyone. We've heard about extraordinary use cases of data that are changing our life. Now I'm going to go deeper and talk about the technology. How do we do that? How do we bring this data to the consumption of use cases? And you were just saying that there are plenty of disconnected assets and we want to connect those disconnected assets, the drones, the LIDAR, the cameras, the sensors of the world. So I'm going to talk to you about 5G and data. The story you're getting here is a bit different from what you heard about 5G so far in the market. And there was one place where we could do a very disruptive approach of 5G. This is DISH. DISH is an entrepreneur company. It's in the US. The US has to be the leader of 5G because it's a software driven and silicon driven ecosystem and the place where silicon and software growth is in the US. So we had to start from there. We started what we called a cloud native 5G networks. Everybody else was telling us it cannot be done. Well, we didn't know that. So we did it and actually we have done it. It's done and it's working now. It's a nationwide, it's the fourth nationwide network in the US and it's across the US now live.

### [01:25-03:42] 5G is for machines, not humans

[01:25] **Marc Rouanne:** So what have we done? Well, actually we looked at 5G differently. I had the privilege of being in the telco industry for three decades and I know that 5G is not the same as before. This is not for humans. Unfortunately, everybody is selling 5G as a better smartphone. I guess most of you have a 5G smartphone and I would guess nobody has seen the difference, right? Because it's not for humans. 5G was done for machines, for data. 4G, 3G, 2G were done for the speed of humans, for the reactions of humans. 5G, and I was part of the engineering of the specs of 5G for the last 10 years, was done for machines. So if you try to sell it as a 4G piece, it doesn't work, and we've seen that across the world. Now once you think different about 5G, then you approach it differently. The current networks, the ones you have in the US, you have three large networks, but it's the same in the rest of the world. They're built on 4G. This technology has been deployed for the last 15 years. It's obsolete, it's complex, it's locked in, it's frozen, and I'll give you two examples. I used to be at Nokia. I was managing the business network of Nokia. We saw WhatsApp coming. I had 1,200 engineers working on applications for messaging and I saw WhatsApp coming. 32 engineers. Every week we had a workforce to go against WhatsApp. We lost. Why did we lose? We had the best engineers. We lost because the networking is so complex in telco that we could not compete. I'll give you another example. The telco industry is a two trillion dollar industry in the world. COVID comes. All of a sudden the number one communication media becomes your computer and video conferencing. Guess what? The telco industry misses it 100%. The Teams, the Webex, all these are over the top. Why? Because the telco industry could not react on time. By the time they started doing their application, it was taking two years. So we had to change that.

### [03:42-05:41] Cloud-native connectivity

[03:42] **Marc Rouanne:** So the way to think of a 5G modern network is top down. You have to start without telco. You have to start from the cloud and that's what we did. And then you plug in the telco back into it. So you reinvent the networks from the use case of the machines, of the data, from the cloud. And this is what we've done. Everything we've done is in the cloud. And then you can start reimagining the way you're distributing the service. An API, full programmable software driven capability. Much simplified. Impossible to do with a bottom-up legacy 4G+ network. Now if you think of it, all of a sudden the connectivity is bringing you the power of data. So I'm not talking connectivity for humans. That's what we've done with smartphones, which is very successful. Each of us spends about three hours per day on a smartphone. That's way too much, but that's the way we act now. This is 4G. With 5G this is about connectivity and data and machines. Once you do that, then you unfold completely the power of the enterprise. And each enterprise wants to have their own virtual network. When you go to an enterprise and you ask them what they want, actually they want to bring their analytics, their knowledge, their data to their assets. They want to pull the data up. But you know what? They don't care about the network. Nobody cares about the network. If you ask them how do you get your data? Is it Wi-Fi, 4G, 5G? Is it LoRa? Most people don't have a clue. They don't care. It's transport. That's our job to take care of that in a very transparent manner so that your engineers can have access to the data they need and then develop the new services. And that's what we do with Palantir. We bring the data to the usage of the applications and the consumers.

### [05:41-07:27] Simplifying enterprise access

[05:41] **Marc Rouanne:** So think about a vision where you meet the data where it is. You don't have to worry about connectivity. You don't have to worry about subscriptions. You don't have to worry about SIM cards, about modems. You just discover and have access to your data. You have a drone. You connect to your drone. Who knows how you connect? It doesn't matter. We take care of that. Today when you connect to the internet, you don't know where the traffic is going and nobody cares. It has to be the same with wireless. Once you overcome all these challenges, then you can start developing a lot of new applications that we have seen before, because the requirement and the needs from the industries are massive. So the picture I want to leave with you is that this is not about 4G+. So relax. The fact that you don't see why your phone is doing 5G, it doesn't matter. It doesn't matter. Relax. 4G is good. 5G is good. It doesn't make any difference. But it makes difference for machines. And it has to be global. If you are servicing, most of you have global businesses. You don't want to know which network you use, which coverage, which SIM cards. You just want to access all your subscribers. So the way we're developing a network actually is that we have partnerships with our friends from T-Mobile, AT&T. So when you lock on our network, you have the coverage of all of us. And why would you know? I mean, it's just mobility, right? You can do roaming inside, outside the US. Nobody cares. This is again not 4G+. Now think about this true $2 trillion industry. On the left, you have the stage of where we are. Best effort quality. Sometimes it works. Sometimes it doesn't work. Well, coverage holes, dropped calls, and SIM management, SIM cards.

### [07:27-09:54] Full enterprise control

[07:27] **Marc Rouanne:** The way we're moving into the next generation of networks is a full enterprise control network where you control your policy. Where do you put your traffic? When do you upload? When do you upgrade your devices? You decide based on your costs, your emergency, your requirements, traffic steering, security, your own security, identity management. Why would you have SIM card identity management? Nobody uses that anywhere else. We all use mails, passwords, certificates. That has to be managed by the enterprise, not by the carrier. Data control. Who wants to expose their data to the cloud? Nobody does. Everybody has to be able to control where they put their data, right? And then an open ecosystem. There are tons of devices that need to be connected and it should not depend on the certification of one or two carriers. So the way to think of it is your data, your network, right? Your Ontology. And then you decide, not the carrier, how you move your data, how you combine your data, how you share your data. You decide, you control, your CIOs are in control. And how are they in control? Well, through APIs. And I'm going to show you that. But before I show you that, let me talk about what we did for ourselves at DISH. We were lucky that based on our FCC requirements, we had to deploy a nationwide network. So we just built it. So we're building it at a rhythm of about 1000 sites per month. And each site is a data center. So we have actually built in the US the largest, in the world, edge cloud of the world, where we have thousands and thousands of data centers across the US. And once we understood that we were building the largest distributed edge, we had to start managing data for ourselves. Observability, manage our mini data centers, understand all the traffic, the flow. So we built this connected observability for ourselves. And now we're saying, well, actually, this is exactly the same everybody, every enterprise needs, they need to connect to their edge. Our edge happens to be a 5G tower, your edge could be a drone, it could be a robot, it could be a video surveillance camera, but this is the same we have built for ourselves.

### [09:54-13:34] API-driven consumption

[09:54] **Marc Rouanne:** So how do you expose that as a consumption, simple consumption service? Well, you have to think developers first, all of you are working with your own developers, and they are thinking about the applications. These people want simple connectivity, they don't care, they don't want to waste time. So our job together with Palantir is to expose connectivity as a simple API. So think about an emergency dispatcher, right? He has to connect a drone with an ambulance. Does he need to know he has a VPN, a certification? No, he wants to connect a 4K camera to the ambulance, click, click, that's it. That's an API. That's the way to think of it, right? And he doesn't care how we do it, as long as he knows he has his feet [?] that is secured, that has the right quality. And he does it for one hour, 20 minutes, and then done, right? That's the way we think. So one of you, I'm sure you have seen such diagrams, the way we expose it is by different modules, like you think of AWS, Azure, you take all these APIs, you know, those black boxes, and you start putting them together as a Lego. That's your service. So your service, again, with your emergency dispatcher, could be I monitor the ambulance availability, I monitor where it is, its location. So I want to have the location of my device, I want to know if my devices inside the ambulance, they still have battery, I want to understand if there is congestion, or if the 911 has full priority, I want to see this with simple clicks. This is what it depicts. So you have connectivity, you have analytics, you have visibility, and then you can start correlating that data for all those emergencies or applications you have in the field. So that's a use case that one of our customers has been developing. I mean, just by connecting all those bricks that we expose, so you don't see any SIM cards, you don't see any complex negotiations or what, you just click like you go into AWS or Azure. So as a result, for business people that have their, you know, retail, car, logistics business, what they see is just a way of connecting all their applications. But 5G disappears. They don't know if it's 5G, Wi-Fi 6, 7, satellite, they don't know if we're roaming on T-Mobile or AT&T, or if we have our own towers, who cares? As long as you have all those capabilities that are meshed together, and that's our job to do it. And that's our job to take the complexity out of the hands of your developers and CIOs, because they don't have the time to do that, right? What they should focus instead is on the marketplace, on the top of the pyramid. And they should let us do the heavy duty, boring work of the engineering of the technology, which is data, connectivity, security, so that they can meet the data where it is. And then they can consume their data, which is their job. We understand nothing about the analytics of all those different domains. But what we understand is the connectivity, the exposure at the speed of the machines, not at the speed of humans, and at the scale of machines. And that's what we've built in the US. That's what is live now. And that's what we're starting to expose together with Palantir. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| DISH network | Fourth nationwide network in the US, live across the US | 01:12 |
| Speaker's time on 5G specs | Last 10 years | 01:44 |
| Age of 4G technology deployment | Last 15 years | 02:14 |
| Nokia engineers on messaging applications | 1,200 engineers, versus 32 engineers at WhatsApp | 02:46 |
| Telco industry size | Two trillion dollars | 03:17 |
| Time telco took to launch an application after COVID | Two years | 03:17 |
| Average smartphone use | About three hours per day | 04:22 |
| DISH build rate | About 1000 sites per month, each site a data center | 08:36 |
| Roaming partners | T-Mobile and AT&T | 06:28 |
| Example session length | One hour, 20 minutes | 10:17 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:38 | Dish | DISH | high | Company name, written in capitals in the title |
| 10:17 | feet | feet [?] | low | Likely a different word ("pipe" or similar), but not certain, so raw wording kept |
| 11:20 | breaks | bricks | medium | Follows the Lego building-block analogy |
| 12:22 | preamid | pyramid | high | "Top of the pyramid" in context |
| 12:53 | is life now | is live now | high | Network is described as live |
