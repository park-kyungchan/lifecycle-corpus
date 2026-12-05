---
event: aipcon7
index: 2
video_id: RRmIxjErmCI
title: "Revolutionizing Customer Experience with Fleet OS | Hertz at AIPCon 7"
url: https://www.youtube.com/watch?v=RRmIxjErmCI
duration: 8:01
session_type: customer-talk
speakers:
  - name: Tim Langley-Hawthorne
    role: Executive Vice President & Chief Information Officer, Hertz
products: [Palantir, Foundry, AIP]
organizations: [Hertz, Palantir]
summary: Tim Langley-Hawthorne, Hertz EVP and CIO, describes the fleet operating system Hertz built on Palantir Foundry and AIP across more than 11,000 locations. A demo of a fleet control tower shows an AIP airport disruption agent detecting weather-driven problems in Atlanta and suggesting staff moves and overtime, with employees accepting or rejecting overtime in a mobile app. He ties this to the goal of right car, right place, right time, and closes by inviting attendees to see a Hertz Shelby GT500 Mustang.
keywords: [hertz, fleet operating system, fleet control tower, car rental, workforce management, aip agents, foundry, airport disruption, overtime, human in the loop, orchestration, android app]
source: palantir/raw/talks/aipcon7/aipcon7-02-RRmIxjErmCI.md
corrections: 5
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Revolutionizing Customer Experience with Fleet OS | Hertz at AIPCon 7

## TL;DR
- Hertz operates a fleet of more than half a million vehicles from more than 11,000 locations across 160 countries and has been in business more than 100 years.
- Hertz works with Palantir on fleet management and workforce management, building what it calls a fleet operating system on Foundry.
- A lightweight Foundry app on small, cheap Android devices gives lot transporters the next best action for each car, replacing a previously manual process.
- In the demo, an AIP airport disruption agent flags weather-related issues at Atlanta, and Foundry suggests moving employees to returns and requesting overtime.
- Employees receive an overtime request in their app and can accept or reject it, and the response feeds back into the model to optimize the next several hours.
- The system orchestrates customers, vehicles and workforce, bringing AI to an operation historically run on two-way radios and dispatchers, toward "right car, right place, right time."

## Outline
1. [00:00-01:06] Introduction to Hertz
2. [01:06-02:41] Fleet operational challenges
3. [02:41-05:10] AI-enabled fleet control
4. [05:10-06:10] Automating workforce tasks
5. [06:10-06:58] Connected operating system
6. [06:58-08:01] Closing and vehicle showcase

## Transcript

### [00:00-01:06] Introduction to Hertz

[00:00] **Tim Langley-Hawthorne:** Good morning everyone. I was sitting in this audience three years ago and I'm really happy to be here today to share with you all a little bit about what we're building with Foundry, and what we have built with Foundry to generate and build what we call our fleet operating system at Hertz. Hopefully some of you have rented [?] cars before. I'm sure you've heard of us. We pioneered this business. We've been in business more than 100 years and we are the most recognizable brand in the world in car rental. We operate a fleet of more than half a million vehicles from more than 11,000 locations and across 160 countries around the world. This is a scale business, and in partnership with Palantir we've been focusing around fleet management and workforce management, and I'll give you some demos today of some of the things we've built and some of the things we're building. This is all around our purpose and our mission for our customers, which is making sure we have the right car at the right place at the right time. So, come in with me to car rental and I'll take you a little bit behind the scenes this morning of some of the things you probably don't know go on behind the scenes.

### [01:06-02:41] Fleet operational challenges

[01:06] **Tim Langley-Hawthorne:** So, think about the point when you return the car and the next person picks up the car. There's a lot of things that have to be orchestrated during that period. We may need to do an oil change. We may need to change tires on the vehicle. We obviously have to clean it, right? We have to move cars around the lot. This is quite a complex orchestrated activity that we try and condense to as short an amount of time as we can. And why do we do that? Obviously, we want efficiency. We want to minimize our maintenance cost. But more importantly, we want to make sure that we have the car available for you that you've reserved. So, here's a little bit of behind the scenes. You can see here one of our vehicle service associates that cleans the car. That's a fuel island. You can see the gas pumps there in the background. This is at our Atlanta location. You can see in the middle one of our transporters that actually moves the cars around the lot and moves it through those different activities that I talked to you about. And then you can also see here, which we'll show a little bit of a demo shortly, a very lightweight app that we've built on Foundry and we've deployed on small cheap Android devices on our lots for our transporters that is giving them the intelligence to do the next best action with each of those cars. This was an incredibly manual process previously and we'll talk a little bit more about that shortly.

### [02:41-05:10] AI-enabled fleet control

[02:41] **Tim Langley-Hawthorne:** So let's zoom up. This is what we call our fleet control tower. You can see here all of our large US airport locations are represented here. And we've got some AIP agents running there below. We've got an airport disruption agent running on the left. And let's take a little dive down into there and see what's happening in Atlanta. So this agent has been running. It's been identifying potential issues with weather, flights, demand from customers. And I think there's something that's happening in Atlanta with weather. You can see here times of returns, times of pickups. We have some staffing issues later in the day. And in the middle here, you can see this is a bird's eye view of our Atlanta location and the different areas. And you can see we have some potential problems coming up here in returns and in cleaning. Front desk stalling [?] seems fine. And then down below you can see an almost near-real-time flow of where the vehicles are moving through all these locations. This is just one location. You take this out to thousands of locations and hopefully you get an understanding of the complexity that we're trying to orchestrate better through the use of Foundry. So let's go in and see a little bit what AIP has picked up here in Atlanta. You can see here that we've got some issues building later in the day around a dirty car backlog and the returns queue. And it's all been driven by some weather events there that are not only impacting flights that are coming in, but it's also impacting the ability for our customers to return their cars because the roads are all backed up coming into Atlanta. So what are we going to do about it? Let's look at some suggested actions. So, what Foundry has suggested here is that we move some employees away from front desk, main counter, and the exit gates into returns because we know we're going to have a surge of returns later in the day. We've also identified we need some overtime, right? We're going to need some folks to work a couple more hours in the day to be able to cope with these issues that are potentially building. We also have the ability to add human context and human-in-the-loop information. Let's say we have one of our customer service representatives on the front counter. It's her birthday today. I don't want her to have to work overtime. We can add that in and she would be removed from the logic around asking for additional overtime.

### [05:10-06:10] Automating workforce tasks

[05:10] **Tim Langley-Hawthorne:** Let's dive in and see how this actually shows up for the actual employees there on the lot. And they will actually get in their app, after we've run the orchestration, you can see here in the app they will get a notification that asks them would you like to work overtime? You can either accept or reject depending on what they do. That will then get worked back into the model and then optimize the operation for the next several hours. So let's see what that did. You can now see our charts. We've moved some of the issues. It was no longer all red there on backlogs. We've also seen that where we were red in returns and red in cleaning, it's now amber. Now, front desk has actually gone from green to amber. But that's because, remember, we've moved staff out of the front desk into those other areas of the operation so we can more smoothly balance the workforce with the customer demand and those events that are going on.

### [06:10-06:58] Connected operating system

[06:10] **Tim Langley-Hawthorne:** So, what does all this mean? This is a connected fleet operating system and it really orchestrates customers, vehicles and a workforce. Those are the three critical components for a business like ours on the ground to make sure that we can drive efficiency and we have clean vehicles available for when our customers want to pick them up. So for our customers, this is all about making sure the car you reserved is there when you arrive. From an efficiency perspective, it's bringing AI into an operation that was historically run on two-way radios. It was run on dispatchers. It was run on people running around the lots talking to people rather than using an app to communicate that. And finally, it's optimizing our labor and making sure we have the labor deployed to the parts of the operation that are most critical.

### [06:58-08:01] Closing and vehicle showcase

[06:58] **Tim Langley-Hawthorne:** And it's all in pursuit of our ultimate goal of right car, right place, right time. So, speaking of which, I actually have a task and this is related to right car at the right time. So, I'm going to accept the task. I've been asked to move one of our Hertz Shelby GT500 Mustangs down here today to the AIPCon event. Only 25 of these vehicles have been produced and they honor 60 years of American Shelby manufacturing of these cars. [Applause] [Music] We're going to break. I would love you to join me outside. This is a classic piece of American muscle car engineering. There's only 25 of them. You can rent it tomorrow at SFO if you like. I'd love to see everyone outside and see one of our Hertz Shelby Mustangs. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Years in business | More than 100 years | 00:02 |
| Fleet size | More than half a million vehicles | 00:02 |
| Locations | More than 11,000 | 00:02 |
| Countries | 160 | 00:02 |
| Transporter app | Lightweight Foundry app on small, cheap Android devices | 01:52 |
| Demo location | Atlanta, with an AIP airport disruption agent | 02:30 |
| Demo drivers | Weather, flights and customer demand create a dirty car backlog and returns queue | 03:48 |
| Suggested actions | Move employees from front desk, main counter and exit gates to returns; add overtime | 04:17 |
| Post-orchestration result | Returns and cleaning go from red to amber; front desk goes from green to amber | 05:22 |
| Hertz Shelby GT500 Mustang | Only 25 produced, honoring 60 years of Shelby manufacturing; rentable at SFO | 07:06 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:02 | Palunteer | Palantir | high | Company name, misrecognized |
| 00:02 | rendered cars | rented [?] cars | medium | Context of car rental audience; "rented" is likely but marked uncertain |
| 03:08 | Front desk stalling | Front desk stalling [?] | low | Likely "staffing" given context, but kept raw as not certain |
| 07:06 | Herz Shelby | Hertz Shelby | high | Company name |
| 07:46 | Herz Shelby | Hertz Shelby | high | Company name |
