---
event: devcon3
index: 5
video_id: m3G9oKIr6Xs
title: "Code in Production: HCA Deploying AI in Healthcare at Scale | DevCon 3"
url: https://www.youtube.com/watch?v=m3G9oKIr6Xs
duration: 17:33
session_type: code-in-prod
speakers:
  - name: Cinny
    role: Marketplace team (Palantir)
  - name: Ben Spears
    role: AVP Product Owner, HCA Healthcare
  - name: Colton Langianese
    role: Director, HCA Healthcare
products: [Foundry, Ontology, OSDK, Workshop]
organizations: [HCA Healthcare, Palantir, Dynatrace, Apple, Google Play]
summary: HCA Healthcare describes Tempani, its Foundry-based staffing and scheduling product, now in almost half of its hospitals, and how it keeps release velocity and stability at scale. Ben Spears covers the on-site approach, OSDK adoption (40-minute solver runs cut to two minutes), internal support teams, innovation hubs and monthly stable releases. Colton Langianese demonstrates a React Native mobile app for nurse managers built on OSDK, which reached MVP in three months and release seven five months later.
keywords: [hca healthcare, tempani, staffing, scheduling, osdk, foundry, ontology, release management, stability, mobile app, react native, branching, innovation hubs, nurse leaders]
source: palantir/raw/talks/devcon3/devcon3-05-m3G9oKIr6Xs.md
corrections: 7
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Code in Production: HCA Deploying AI in Healthcare at Scale | DevCon 3

## TL;DR
- HCA Healthcare uses Foundry to generate nurse schedules in its Tempani product; nurse leaders' schedule creation went from 15 hours every four weeks to two hours.
- HCA started with Palantir in January 2023 with one department and, about two and a half years later, is in almost half of its hospitals and 1,800 departments.
- Adopting OSDK cut schedule-generation (solver) time from about 40 minutes to two minutes.
- HCA still makes about four PR pushes a day in production, using branching and facility-limited rollout, while 95% of users are on stable monthly releases.
- A consulting company built a mobile MVP in three months against a sandbox using OSDK without touching Foundry directly; five months later the app was on release seven.
- The mobile app is built with React Native and Expo, sits on HCA's own design SDK, and supports rosters, shifts, swaps, time and attendance, and a My Unit view.

## Outline
1. [00:00-01:13] Host introduction and Tempani overview
2. [01:13-02:53] HCA Healthcare background and choosing Palantir
3. [02:53-04:32] On-site approach, Tempani scheduling results and Foundry as the operating system
4. [04:32-06:14] OSDK for custom workflows and solver performance
5. [06:14-08:26] Maintaining velocity while scaling the support and implementation teams
6. [08:26-09:38] Innovation hubs and the iteration stability curve
7. [09:38-11:27] Platform stability, monthly releases and downtime procedures
8. [11:27-13:41] Building the mobile app with OSDK and managing releases
9. [13:41-15:22] React Native, OSDK and the HCA design system
10. [15:22-17:33] Live demo of the manager mobile app

## Transcript
### [00:00-01:13] Host introduction and Tempani overview

[00:05] **Cinny:** Hello, welcome back. I am Cinny from the Marketplace team, and I'm really excited to be introducing Ben and Colton today. Yesterday, you heard from Raj and I talk about DevOps, release management, and the different levels of workflow building. And today, you'll hear from Ben and Colton from HCA on how they've implemented that in practice. You'll also hear about their additional investments that they've made to further enhance the stability of their releases while maintaining dev velocity. You'll also hear about their strategies in lower environment management, which I think is a super interesting model for enterprises with existing production Ontologies wanting to set up smaller dev environments. With that, I'll hand it over to Ben to get us started.

[00:38] **Ben Spears:** Perfect. Excited to be here. We at HCA Healthcare have a great partnership with Palantir and happy to share our story. We'll talk a little bit about the history of our product that we call Tempani, how we manage it at our current scale, and then Colton's going to lead a demo.

### [01:13-02:53] HCA Healthcare background and choosing Palantir

[01:13] **Ben Spears:** So HCA Healthcare, we are a large healthcare provider in the United States. We have 186 hospitals, 300,000 employees, 100,000 nurses, and have the privilege of taking care of 42 million patient encounters on a given year. And after COVID, we realized that we had an opportunity. We needed to kind of advance further along our digital products and digital workflows as technology has gotten better to take advantage of the shifts in AI. And we wanted to start with staffing and scheduling. And the reason we did that was people are our most valuable resource. They're often a kind of constraint with growth, and we wanted to have the right people in the right place at the right time. But in order to do so, we needed to kind of go back in the scheduling process and build the best schedules possible. And so we started and we were kind of looking at vendors. We tried to do this internally and we were intimidated at our scale. We reached out to partners. A couple of vendors actually told us no, and then we kind of found our way to Palantir and became fast friends. We started our contract with them in January of 2023. We started with just one department. And fast forward two and a half years later, we're now in almost half of our hospitals, 1,800 departments. And the one thing that has stayed constant throughout this whole process has been this commitment to be on site. I think about why the partnership has gone so well is because going into this, we both had the same approach. In healthcare, we have complex workflows that is being driven by the people doing the work.

### [02:53-04:32] On-site approach, Tempani scheduling results and Foundry as the operating system

[02:53] **Ben Spears:** And it wasn't something that we were going to be able to design in a central location and just push out and have the adoption that we were looking for. We needed to go on site. And so that's something we still do today. We prioritize today because that's the key to understand the complexities. And so we think about our solution. We call it Tempani. What we're doing is we are generating a schedule for our nurse leaders. That's a process that they were doing on a monthly basis. If you think about an organization, we have over 3,000 nursing departments. Every four weeks, they were spending 15 hours on it. We've got that process down to two hours. Once that schedule gets posted, life happens. People leave the department, volume changes, whatever it may be. And there's changes to the schedule that happen. We call it decision support. But we're making recommendations. What is the next best action for our nurse leaders to do so? I think what makes our solution unique and why you see the big numbers on the screen behind me with some of the users is Foundry is more than just an intelligence layer for us. It is truly the operational source of truth. It is our operating system. Our staff nurses are going into Foundry to enter when they want to work. It's how they see their schedule. It's how they do PTO requests. If you think about our journey, and I want to highlight OSDK here, when we started, it didn't exist. As we've moved along, we started our first priority with speed. We wanted to build something quickly. That was something that really attracted us to Palantir. But the pre-built widgets were great for that.

### [04:32-06:14] OSDK for custom workflows and solver performance

[04:32] **Ben Spears:** But as our scale grew over time, we needed to have some of the nuances that the pre-built widgets didn't give us. And that's where OSDK came in. We started to make investments in high visibility workflows where we build them customly in the custom React. And then they're leveraging OSDK in the back end where we can have custom workflows. And then we'll also talk about how we've leveraged OSDK for a mobile app that Colton's going to demo here soon. The other thing that I want to highlight is OSDK did not just give us UI, UX benefits, but also benefits to the solver. So that schedule generation that I was talking about, when we first started, it was taking us about 40 minutes for someone to click a button and then output the schedule. That was largely due to some of the memory of the inputs that was needed. We were calling in multiple datasets that had large datasets. And because we needed to parse them down to the information just for that department, and then also write back to those datasets for just that department, it was taking a long time. We were doing it in batches, but it wasn't just as efficient as possible. So because of OSDK, we can call, read, and write APIs to parse down the information just to what's needed. And we're able to go from that 40 minutes of where we started to two minutes. That's a change that we just had in the last two weeks, but has been really felt as we implemented on site. And the other thing I want to highlight on this slide before I move forward is we've maintained velocity. At the beginning, it was really easy to make changes.

### [06:14-08:26] Maintaining velocity while scaling the support and implementation teams

[06:14] **Ben Spears:** We were on site with the 20 users that we had. We were talking to them, making the changes live based on feedback that they were giving to us. We can't do that now that we have 3,000, 4,000 nurse leaders, 40,000 staff members. And so we're still making kind of four PR pushes a day in production. But through the ability to branch them, put them into certain facilities but not others, we can do so in kind of a safe manner that's not impacting the majority. I think another thing that has made our process work well is the ability to onboard kind of the HCA support and team members to this process. We started, we were heavily resourced by Palantir. They were the engineering team. But over the course of time, we really matured. We've been able to build out an internal development team. We've been able to build out Service Central, which is our kind of ticket support system. And they're not just intaking tickets, but they're able to action on some of those things. So our level two and level three has been able to act on the volume. And when you have the user base that we have, there was a point in time before we onboarded them when we only had nine facilities that it was overwhelming to the engineering team. Our dev team was overwhelmed with day-to-day tickets and issues and questions that they couldn't focus on the work. The other thing I would call out is our implementation team. We have a whole team that's dedicated to rolling this out across the organization. With our size, we can't just build a solution. It's a whole other animal to take that one solution from facility one to facility 186. And they've truly become experts. They're also a great liaison to the team and also a feedback loop for us. They are there every day implementing at sites, running into new challenges, new workflows that they need to accommodate. And they're bringing that pathway and feedback loop back to the development team of how we can make Tempani better. The last thing that I'll call out that I think has worked well for us is what we call innovation hubs. And these are real hospitals that we partner with within HCA.

### [08:26-09:38] Innovation hubs and the iteration stability curve

[08:26] **Ben Spears:** We leverage them to test products that may not be fully ready. So they know the agreement. We do a lot of testing with them where we can bring something that may be 85% of the way there. We're going to offer them a lot of onsite support and extra hands-on training and learning. But we can start that iteration wheel really faster, much faster than waiting until something's built and then rolling it out. Going back to the commitment by both teams to wanting to be onsite, this gives us that avenue to get feedback really quickly. As well as very honest feedback. We have great relationships with these sites that we attend often. And they trust us. They know that we have this shared vision in mind. And it's been good to kind of see that relationship build out and see the relationship between them and the developers to really help us make this process better. The last thing that I've kind of led up to now is moving what we call this iteration stability curve. Probably when we were around site 9, stability became a big priority for us. We no longer could kind of be just making changes on the fly. We needed to offer stability to the organization.

### [09:38-11:27] Platform stability, monthly releases and downtime procedures

[09:38] **Ben Spears:** And we've made intentional investments and processes into the platform to help support this. I would also say that the Foundry platform's really plugged in well to the existing monitoring things that our IT organization already had. We used Dynatrace. We were able to plug that in. Other kind of support and monitoring tools we were able to do as well. And so if you look at kind of where we are two years later, we still in very localized areas will test pilots in production at certain departments and make changes on a daily basis. But because of the investments we made in the platform, we can do that with even more stability that we had than two years ago. And honestly probably faster as well. But then at the same time, 95% of our users are on this stable monthly releases. Stability is their number one thing that they're getting. They're getting consistency. And the core functionality is not changing. There's other internal dependencies within HCA that leverage Tempani for that information. And so we don't touch those parts of the Ontology. We don't touch those workflows unless there's a ton of communication around it and kind of included in that monthly release. With Tempani and Foundry being the operating system for our staffing and scheduling, stability is really important. And so we've invested in downtime procedures where if we have a downtime, we can send the schedules out in 15 minutes. So we can hit the button, email blast goes out with the current schedule, the next schedules. It's investments like that that give us confidence as well as tracking kind of quarter over quarter stability. And so with that, I'm going to turn it over to Colton, who's going to give a really cool demo about the manager project that we did on the mobile apps.

### [11:27-13:41] Building the mobile app with OSDK and managing releases

[11:27] **Colton Langianese:** Perfect. Thank you, Ben. So as Ben mentioned, we've been on this journey with the Palantir team for a while now. And about eight months ago when the web version was progressing and kind of maturing, the leadership team at HCA came to us and kind of tasked us with bringing functionality to the nurses anywhere. And so what that looked like was a mobile app. And as Ben mentioned, with the OSDK, we were able to make that possible. So we brought on a consulting company that was able to build an MVP mobile application in three months. With the OSDK, they didn't even have to touch Foundry Palantir at all. So they were able to do all of the development and hit those functions with the APIs and build that and get us to MVP in three months. After that, my team took over, and we've been able to keep the speed that we were able to do because of the OSDK. To where we are now five months later, we're already on release seven and delivering functionality to the users and having that functionality in their pocket. And then as Cindy mentioned, we kind of have like a, from the presentation yesterday, we kind of have like a mixed approach in how we manage this and how we're able to kind of keep that speed. So what we do is using Foundry branching, Workshop versioning, and unit tests, we do all of our stuff. We have like a code-first approach in production. So we're able to do a lot of that stuff directly in production. And then we do weekly releases back down to our sandbox. What that allows us to do is kind of going back to the consulting company that we brought in, is that they were able to go in there and do development as a third-party vendor against that sandbox environment, while still working with like a production Ontology, while working with production-like resources in that kind of one Ontology space.

### [13:41-15:22] React Native, OSDK and the HCA design system

[13:41] **Colton Langianese:** That gave us a lot of agility and brought us kind of to that speed, to market, and allowed us to do that. So now what I'm going to do is I'm actually going to switch over to my laptop and kind of talk through the mobile app. So one of the things that we wanted to do from an HCA perspective with this mobile application is we wanted to be able to use our own design system. So UI, UX, it's very important within HCA. We have our own COE for it. And the way we were able to accomplish that is building a React Native with the OSDK. And what that kind of gave us is this React Native app uses Expo, so we can do front-end development one time and deploy it to both Apple and the Google Play stores. And it uses an atomic design methodology, which will then also go back into a Neutron SDK, which is the HCA design system. So not only do we have the OSDK, but we also have our own design SDK, which allows us to go to any mobile app in the future. And the main part of that development is going to be the TypeScript functions to make that available in the OSDK. It allows us to bring mobile apps to market way quicker than, I think, anybody within the HCA sphere that's not using Palantir as a back-end. So super excited about that. And then I wanted to show you guys some metrics.

### [15:22-17:33] Live demo of the manager mobile app

[15:22] **Colton Langianese:** This is just some user metrics from the Apple Play Store [?]. You can see as we're growing, as we're expanding and going out into different hospitals, and the web version is bringing that, we fall closely behind and release our app along with that. And then live demo, so bear with me. This is the mobile application. This is hitting our sandbox environment, so it's all notional data. But you can see it's a pretty slim application, but it gives our nurses the ability to manage their workforce. So it's for the managers, the leaders at the hospital. They can see their day-to-day, daily roster. They can see who's working, who's on the schedule. They could add staff if they see somebody missing, so it'll allow them to go in there. And then they can also go in and check the shifts that those people are working and see what their FTE commitment is over that schedule period. So they're hitting the metrics. It allows them to swap shifts with people, modify the shift, move them around, manage them how they need to. And then the newest functionality that we've put in here is a time and attendance. So this brings in the other piece of allowing them to manage their resources. So they can see if they had any attendance occurrences in that day or that schedule period. And then it allows the staff, so we have another mobile app that the staff use that they can challenge if they have an occurrence. They can challenge those, and it comes straight into this to where the manager can look at the challenge and either approve it, escalate it, any of that kind of stuff. And then they have a My Unit view so they can see all the resources that they have within their unit. And that's the demo.

## Key facts
| Fact | Value | Time |
|---|---|---|
| HCA hospitals | 186 | 01:13 |
| HCA employees | 300,000 | 01:13 |
| HCA nurses | 100,000 | 01:13 |
| Annual patient encounters | 42 million | 01:13 |
| Palantir contract start | January 2023, starting with one department | 02:19 |
| Current footprint (about two and a half years later) | Almost half of hospitals; 1,800 departments | 02:19 |
| Nursing departments | Over 3,000 | 03:23 |
| Schedule creation time per nurse leader (every four weeks) | 15 hours down to 2 hours | 03:23 |
| Solver run time after OSDK | About 40 minutes down to 2 minutes (change made in last two weeks) | 05:43 |
| Users | 3,000 to 4,000 nurse leaders; 40,000 staff members | 06:14 |
| Production PR pushes | About four per day | 06:14 |
| Facilities when support/dev team was overwhelmed | Nine | 07:20 |
| Innovation hub testing readiness | Products around 85% of the way there | 08:26 |
| Stability became a priority | Around site 9 | 09:02 |
| Users on stable monthly releases | 95% | 10:15 |
| Downtime schedule distribution | Schedules sent out in 15 minutes | 10:50 |
| Mobile MVP delivery | Three months, by a consulting company | 12:00 |
| Mobile app release count | Release seven, five months after MVP | 12:33 |
| Releases to sandbox | Weekly | 13:08 |
| Mobile app front end | React Native with Expo, deployed to Apple and Google Play stores | 14:17 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 03:23 | Nespex action | next best action | medium | Misrecognition; "next best action" fits the decision-support context (recommendations for nurse leaders). |
| 07:55 | Timpani | Tempani | medium | Product name is "Tempani" elsewhere in the talk (03:23, 10:15, 10:50). |
| 13:41 | HA perspective | HCA perspective | high | Speaker refers to HCA Healthcare. |
| 13:41 | within HA | within HCA | high | Speaker refers to HCA Healthcare. |
| 14:17 | HA design system | HCA design system | high | Speaker refers to HCA Healthcare. |
| 14:49 | HA sphere | HCA sphere | high | Speaker refers to HCA Healthcare. |
| 15:22 | Apple Play Store | Apple Play Store [?] | low | Likely the Apple App Store and Google Play Store, but not certain; raw wording kept. |
