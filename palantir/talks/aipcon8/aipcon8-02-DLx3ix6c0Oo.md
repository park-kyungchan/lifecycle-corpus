---
event: aipcon8
index: 2
video_id: DLx3ix6c0Oo
title: "Transforming Network Planning for Aviation | American Airlines at AIPCon 8"
url: https://www.youtube.com/watch?v=DLx3ix6c0Oo
duration: 11:16
session_type: customer-talk
speakers:
  - name: Anne Moroni
    role: Vice President of Operations Strategic Planning and Performance, American Airlines
  - name: Amit Shinde
    role: Director, Operations Schedule and Block Planning, American Airlines
  - name: Unknown speaker 1
products: [Foundry]
organizations: [American Airlines, Palantir]
summary: American Airlines executives describe how network and operations planning for about 6,500 daily flights was manual, sequential and siloed, and how a year-long partnership with Palantir produced a Foundry-based solution called Vector. A live demo shows Vector surfacing a crew inefficiency, recommending a 15-minute retime of a San Francisco flight, running live checks and optimization models to resolve the resulting conflict, and stress-testing the schedule with network simulation. They state that tens of millions of dollars of value have been unlocked in about a year and that they plan to extend Foundry into an integrated planning platform across network and operational planning.
keywords: [american airlines, network planning, schedule planning, crew planning, aviation, foundry, vector, optimization models, network simulation, retiming, operations planning, integrated planning]
source: palantir/raw/talks/aipcon8/aipcon8-02-DLx3ix6c0Oo.md
corrections: 17
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Transforming Network Planning for Aviation | American Airlines at AIPCon 8

## TL;DR
- American Airlines operates about 6,500 flights a day, carrying 630,000 customers today and 220 million passengers a year.
- Planning is described as manual, sequential and siloed, relying on spreadsheets and emailed attachments between teams.
- Working with Palantir for about a year, the team says it has unlocked tens of millions of dollars in value.
- The solution, called Vector, is built on Foundry and surfaces recommendations such as retiming a San Francisco flight by 15 minutes.
- Live-check models, optimization models and network simulation models resolve conflicts and stress-test schedules against disruptions such as thunderstorms.
- The team plans to expand Foundry into an integrated planning platform spanning network planning and all operational planning teams.

## Outline
1. [00:00-01:48] American Airlines and its mission
   1.1 [00:00-01:11] Introduction and mission
   1.2 [01:11-01:48] Scale of the airline
2. [01:48-04:18] Challenges in planning
   2.1 [01:48-03:03] Planning behind a departing flight
   2.2 [03:03-04:18] Operational constraints and siloed planning
3. [04:18-04:55] Palantir partnership
4. [04:55-10:16] Vector solution demo
   4.1 [04:55-06:42] Inefficient patterns and the Vector solution
   4.2 [06:42-08:19] Crew Advisor and live checks
   4.3 [08:19-09:32] Conflict resolution and optimization models
   4.4 [09:32-10:16] Network simulation and recommended edits
5. [10:16-11:16] Closing and future expansion
   5.1 [10:16-10:55] Demo wrap-up and handoff
   5.2 [10:55-11:16] Future planning expansion

## Transcript
### [00:00-01:11] Introduction and mission

[00:00] **Unknown speaker 1:** Please welcome from American Airlines vice president of operations strategic planning and performance, Anne Moroni, and director operations schedule and block planning, Amit Shinde.

[00:08] **Anne Moroni:** Good morning. So I hope your journey here was smooth, and I hope if you flew that it was on American Airlines. So thank you for your business. My name is Anne Moroni. I'm the vice president of operations planning and performance at American, and I'm here with my colleague Amit Shinde, who's our director of operation strategic planning. Our team's mission, to put it simply, is to build the best possible plan for the airline that will support our incredibly competitive network and deliver reliably, efficiently, and safely for you, our customers, every day. So with that, we're really excited to talk to you about our partnership with Palantir today and what we've been starting to do with Foundry and how we transform the way that we actually build our network. So nearly a hundred years of innovation at American Airlines, and it's led us to be the largest airline in the world, carrying the most passengers and operating the most flights than any other airline. 630,000 customers will fly on

### [01:11-01:48] Scale of the airline

[01:11] **Anne Moroni:** us today. To put it in perspective, that's 220 million passengers a year. 6,500 flights, that's about five times the size of the entire London Heathrow operation, will be operated today on American. And we do this with a phenomenal team. Over 14,000 pilots, 24,000 flight attendants, 35,000 airport employees, and 6,000 mechanics who will work 24/7, 365 to run the operation safely. So, our planning, bear with me for a minute. Imagine you're at a gate ready to board your flight. For

### [01:48-03:03] Challenges in planning

[01:48] **Anne Moroni:** that moment to happen, the planning has started long in the making to ensure that that aircraft is at that gate with the right crew, with fueling, catering, servicing on board, baggage and cargo loaded, the flight plan ready to go, security checks done, and the ground crew and ground equipment ready to push your aircraft. That planning starts months in advance and we'll go all the way to the day of operation, where an integrated operation center will actually dispatch your flight. It's an incredibly complex logistical problem, and unfortunately, as you can imagine, many of you in the room can relate, our current planning is incredibly manual, incredibly sequential, and unfortunately as a result quite siloed. So from outdated UIs, like you can see on the screen, Excel spreadsheets, attachments being sent via emails between teams, we spend an inordinate amount of time trying to actually build the best schedule we can. We rely on expert planners to weigh thousands of different variables and look at many different data points to find the balance between profitability and reliability. And as you can imagine, it doesn't leave a whole lot of room for optimization.

### [03:03-04:18] Operational constraints and siloed planning

[03:03] **Anne Moroni:** Now our schedule build starts at the core of it with demand, making sure that our network is the most competitive and can be to serve our customers' needs. But obviously a lot of operational constraints need to factor in. Fleet is a big part of it. Pilot hours, gate and infrastructure, airspace constraint, the time we need on the ground to maintain our aircraft and to turn our aircraft at the airport. All of that is built by our network planning team into a first version of a schedule that will then be sent over to all of our operational teams, who will then provide feedback, but also build their own plans: workforce plan, workload plan, material plan, ground equipment plan, and you name it. Unfortunately, by the time a team finds an opportunity in the schedule, it is often too late to build in their original plan, or the solution they have in mind works great for them but does not actually work for the enterprise. Fixing a crew issue could actually cause a maintenance issue if it's not thought through the right way. We have to solve earlier in the process as a network, and we have to solve on a continuous basis. Time is against us when we do this. Of course, the world changes as we build those schedules. Things change, and we need to be dynamic and competitive to respond to the market demands. So, we set out to partner with

### [04:18-04:55] Palantir partnership

[04:18] **Anne Moroni:** Palantir to completely redesign this workflow and rethink the way that we do business. And it's been an incredible journey. In just about a year, we've already unlocked millions, tens of millions of dollars of value. The idea here is to actually collect all of this data and integrate the workflows between network planning and operations planning and really unlock efficiencies that otherwise would not have even been visible to our people. The goal again here in what we've been building is to do this continuously, dynamically, because the world keeps evolving. So with that, I'm going to pass it to Amit, who's going to take you a little deeper into what we've built.

### [04:55-06:42] Inefficient patterns and the Vector solution

[04:55] **Amit Shinde:** Thank you, Anne, and good morning, everyone. So for the next five minutes, I want you to imagine that you're the world's best airline scheduler, right? There's a very simple homework problem in front of us. We need to look at that incredibly complex chart that Anne showed, and we need to find all the inefficient patterns in it, and we need to provide solutions from those patterns that help us operate a safe schedule, a reliable schedule for our customers, and most importantly, a profitable schedule as well. So what's an example of an inefficient pattern, right? So consider this example. I have a flight that is coming into San Francisco tonight, and there's a flight departing early morning from San Francisco. Those flight timings just are tight enough where the same crew doesn't have an adequate amount of rest in between, and so the same crew cannot operate the flight that came in and they cannot operate the flight that goes out. As a consequence, that crew has to sit in San Francisco or be a lovely city [?] for an extra day, and we have to ferry in another crew to operate the next day's flight. That's a highly inefficient pattern, right? And we have thousands and thousands of these embedded and hidden in the schedules that we need to go find. Over the last year or so, we've been on a journey with Palantir to try and reimagine our workflows: how do we effectively identify these issues, how do we localize where those issues are happening, and how do we actually fix them. So there's a lot going on on the screen. This is a solution we call Vector. It's obviously built on Foundry, otherwise they wouldn't be here.

### [06:42-08:19] Crew Advisor and live checks

[06:42] **Amit Shinde:** It shows us the critical information, right? Like these are key performance indicators at the top. But there's something really interesting that is happening on the left-hand side of your screen, right? So if you look at the Crew Advisor module, you will realize that instead of us having to go hunt and peck where these inefficiencies are, those are actually being surfaced to me, right? So these are recommendations that the models are scanning the entire network on, and they're saying there's something that I found you probably want to take a look at. So, let's go a little bit deeper into this. As I'm going in a layer deeper, what I see is that it's recommending that my San Francisco flight needs to be retimed by 15 minutes, right? And you would think, like, okay, that's a really simple thing. Like, what's the big deal in that, right? You should be doing that in any case. The problem is this happens to be a notoriously difficult problem. That one flight retime is going to trigger a whole bunch of upstream and downstream constraints that now come into conflict, and I need a mechanism where I'm starting to think through all of these different possibilities as I work through the schedule. To help us with this, there are models that are integrated in the background that provide live checks for me, right? And these checks are looking at: am I creating a gating issue? Am I creating a turn issue? Am I violating any of my

### [08:19-09:32] Conflict resolution and optimization models

[08:19] **Amit Shinde:** standards? Am I violating any of my site barriers [?]? And those models are running continuously in the background, right? The end result of this is I'm going to come into this, and you will realize that it's actually identified a conflict for me. So that 15-minute retime, even if I implement it, the models are now saying that, hey, you have a problem, you need to go resolve this through some other mechanism. And in this case, instead of just dumping that problem in my lap, Vector is smart enough where it is actually going in and looking at what are the other possible ways through which you can solve out of this issue. And in this case, it's looking at some models, these are optimization models, that are saying if you just flow your lines a little bit differently, you have a really good solution, right? So that's what we are going to do. We're not done yet though, right? So from a customer's experience, we need to make sure that any solutions, any augmentations of the schedule can operate not just on beautiful blue sky days that we see here in California most of the time, but also on gray sky days, right? When there are thunderstorms that are happening. So we have integrated network simulation models in the background that are constantly stressing

### [09:32-10:16] Network simulation and recommended edits

[09:32] **Amit Shinde:** our network. They're stressing our schedules, and they're trying to evaluate where are the choke points, where are the break points in the network. So as you can see on the screen, it had identified a potential problem, and at the same time, if you follow the pattern here, it's also going to make recommendations on other edits that I need to do so that I can actually go ahead and fix out of it or solve out of it. This would be a terrible demo if that did not turn green. But this is an actual example. And as a consequence of this, right, the initial proposition was you can save costs by retiming a particular flight, and you had to work through a

### [10:16-10:55] Demo wrap-up and handoff

[10:16] **Amit Shinde:** whole bunch of layers on other constraints that you have to go solve for, and Foundry guiding our analysts, guiding our schedulers all the way through. At the end of it, I'm now confident that the solutions or the schedules that I'm putting out for you are safe, they're reliable, and they're profitable at the same time. With that, I'm going to hand it over to Anne.

[10:16] **Anne Moroni:** So you saw the focus that we've had with Foundry has been on driving those efficiencies out of the network, and a great example that Amit walked through was crew, but the potential for this is a lot bigger, and we want to expand their use of Foundry into this integrated planning platform, from network

### [10:55-11:16] Future planning expansion

[10:55] **Anne Moroni:** planning all the way to all of our operational planning teams and really collapse the workflows to find more areas for efficiencies like we have so far. We're incredibly excited. It's just been about a year-long journey. Like I mentioned, tens of millions of dollars already saved, and we can't wait for what's next. Thank you.

[Applause]

## Key facts
| Fact | Value | Time |
|---|---|---|
| Age of American Airlines innovation history | Nearly a hundred years | 00:31 |
| Customers flying on American today | 630,000 | 00:31 |
| Passengers per year | 220 million | 01:11 |
| Flights operated today | 6,500, about five times the London Heathrow operation | 01:11 |
| Workforce | 14,000+ pilots, 24,000 flight attendants, 35,000 airport employees, 6,000 mechanics | 01:11 |
| Value unlocked with Palantir | Tens of millions of dollars in about a year | 04:18 |
| Solution name | Vector, built on Foundry | 06:11 |
| Example recommendation | Retime a San Francisco flight by 15 minutes | 07:17 |
| Live checks | Gating issues, turn issues, standards, site barriers [?] | 07:42 |
| Conflict resolution | Optimization models suggest flowing lines differently | 08:19 |
| Stress testing | Integrated network simulation models find choke points and break points | 08:57 |
| Planned expansion | Foundry as integrated planning platform from network planning to all operational planning teams | 10:16 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:00 | an Moroni | Anne Moroni | high | Name per video description and speaker self-introduction |
| 00:08 | Ann Moroni | Anne Moroni | high | Spelling per video description |
| 00:00 | Amit Shindai | Amit Shinde | medium | Spelling per video description |
| 00:08 | Amit Chandai | Amit Shinde | medium | Same colleague introduced at 00:00; spelling per description |
| 00:31 | Palunteer | Palantir | high | Company name; partnership with Foundry |
| 01:11 | 247 365 | 24/7, 365 | high | Round-the-clock operation phrase |
| 04:18 | Palunteer | Palantir | high | Company name |
| 04:55 | Thank you an | Thank you, Anne | high | Speaker handoff from Anne Moroni |
| 04:55 | Ant showed | Anne showed | medium | Refers to the chart Anne showed earlier |
| 06:11 | Palunteer | Palantir | high | Company name |
| 07:42 | ret time | retime | high | Context: retimed flight |
| 08:19 | read time | retime | medium | Context: 15-minute retime of the flight |
| 08:19 | in my lab | in my lap | medium | Idiom, dumping a problem in my lap |
| 10:16 | that I'm gonna hand it over to Wan | With that, I'm going to hand it over to Anne | medium | Handoff to Anne Moroni, who speaks next |
| 10:55 | years'sl long journey | year-long journey | medium | Recognition glitch; same journey is "about a year" at 04:18 |
| 05:35 | be a lovely city | be a lovely city [?] | low | Likely "in a lovely city" but unclear; raw wording kept |
| 08:19 | site barriers | site barriers [?] | low | Term unclear; raw wording kept |
