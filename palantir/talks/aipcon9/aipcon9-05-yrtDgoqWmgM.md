---
event: aipcon9
index: 5
video_id: yrtDgoqWmgM
title: "Multi-Domain AI: The Future of Command and Control | CDAO at AIPCon 9"
url: https://www.youtube.com/watch?v=yrtDgoqWmgM
duration: 10:25
session_type: keynote
speakers:
  - name: Cameron Stanley
    role: Chief Digital and Artificial Intelligence Officer of the Department of War
products: [Palantir, Maven Smart System, Ontology]
organizations: [Department of War, Project Maven, DARPA, 18th Airborne Corps, Palantir]
summary: Cameron Stanley, the Department of War's Chief Digital and Artificial Intelligence Officer, recounts how Project Maven began in 2016 under the third offset strategy and why putting AI in the hands of the warfighter was not enough. He explains the decision-centric approach with its nine questions and the idea of coupling a technology flywheel with a process improvement flywheel. A Maven Smart System demo shows detection, course of action generation and action in one system, which cut a kill chain that took hours. He closes with the mission of helping the warfighter win and come home.
keywords: [project maven, third offset, decision advantage, decision-centric approach, process improvement flywheel, maven smart system, course of action generation, kill chain, scarlet dragon, uav ped, department of war, command and control]
source: palantir/raw/talks/aipcon9/aipcon9-05-yrtDgoqWmgM.md
corrections: 9
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Multi-Domain AI: The Future of Command and Control | CDAO at AIPCon 9

## TL;DR
- Project Maven began in 2016 as the Algorithmic Warfare Cross-Functional Team, built around the third offset idea that decision advantage wins wars.
- The first focus was AI for UAV PED, using computer vision models to detect cars and people so humans did not have to stare at screens 16 hours a day.
- The team rejected the hypothesis that getting AI into the warfighter's hands was the answer; the real issue was workflow and how decisions are made.
- The decision-centric approach is a set of nine questions that start with the decision itself, including what data is required and how success is measured.
- Technology development and process improvement should be coupled as two interlinked flywheels.
- Maven Smart System, Palantir's software-as-a-service product, takes a target from detection to course of action to action in one system instead of eight or nine; the process took hours before and took seven years to build out.

## Outline
1. [00:00-01:09] Origins of Project Maven and the third offset
2. [01:09-02:46] Initial approach: AI for UAV PED
3. [02:46-03:22] Scarlet Dragon and the workflow problem
4. [03:22-05:30] The decision-centric approach
5. [05:30-06:40] The process improvement flywheel
6. [06:40-08:52] Maven Smart System demo: from detection to action
7. [08:52-10:25] Future goals and mission

## Transcript
### [00:00-01:09] Origins of Project Maven and the third offset

[00:00] **Cameron Stanley:** Good morning. I want to take you back to the year 2016, because that's really where the story of Project Maven began, even before the project stood up formally as the Algorithmic Warfare Cross-Functional Team, because it became one of the hypotheses: what does the third offset look like? If anybody knows about the offset strategies of the late 20th century, the first offset was basically the function of how do we overcome differences in mass and scale that our adversaries have on top of us

[00:33] **Cameron Stanley:** in order to wield a more effective and agree [?] and a more effective military enterprise. What we saw from the first offset, which was how do you use nuclear weapons to overcome that, that was the first technology offset. The second one was stealth and precision-guided munitions. Secretary Carter, when he was trying to come up with a third offset, said the real advantage that we're going to have in the 21st century is decision advantage. How do you get better decisions faster than your adversary?

### [01:09-02:46] Initial approach: AI for UAV PED

[01:09] **Cameron Stanley:** That's what wins wars. The problem was, in 2016 there were a lot of problems that we could look at for different types of technology, and AI was the one that he wanted to focus on, particularly for Project Maven. And so the Algorithmic Warfare Cross-Functional Team was established to basically say: get AI in the hands of the warfighter, focusing on UAV PED. What do I mean by that? What's happening for our airborne surveillance assets so that humans don't have to stare at screens?

[01:41] **Cameron Stanley:** They get lazy. They get tired. They get distracted. They miss things. And so what we ran into was, let's use AI to try and tip and cue the right systems so that humans didn't just have to stare at a screen 16 hours a day and get tired. So with that, this is where we started, and the hypothesis was if we got hit at [?] AI in the hands of the warfighter, it would work. We developed some of the best computer vision models possible. They were built on our data, deployed on our systems, everywhere in the world that we could possibly integrate it.

[02:14] **Cameron Stanley:** We were integrated. You could detect cars and people; that was our primary challenge back in the global war on terror days. And so we actually fielded these systems quite robustly across the entire landscape. But the problem wasn't ISR PED per se; that was one problem. The bigger problem was the fact that our processes were not set up and our technology was not set up to use data-centric techniques in order to make better decisions faster. That just solved the problem of one individual in the entire chain.

### [02:46-03:22] Scarlet Dragon and the workflow problem

[02:46] **Cameron Stanley:** The real problem we were trying to solve was this. This is an image from a theater operation center in Scarlet Dragon. Scarlet Dragon is an exercise that Project Maven ran with the 18th Airborne Corps, and what you can see there is a bunch of static pictures, whiteboards. Don't be distracted by the screen that doesn't have any automated things on it; that's just PowerPoint slides. We literally were trying to push AI detections into workflows that humans were limiting on [?] our outputs and our outcomes that we were trying to achieve.

### [03:22-05:30] The decision-centric approach

[03:22] **Cameron Stanley:** And so we rejected the hypothesis that getting the AI in the hands of the warfighter was the right answer. What we really needed to do was take three steps back and say, the real issue isn't AI, the real issue is workflow. How are we making decisions? And that's when we came up with what I call the decision-centric approach. For the decision-centric approach I came up with nine questions. There are other approaches out there; this is my easy one, mainly because DARPA has their nine questions, so I felt like I should have my nine.

[03:55] **Cameron Stanley:** So when you're thinking about trying to improve decision-making processes, you always have to start with the decision. You also have to look at how the decision is made today. What part of the process are you accelerating? What data is required to make the decision? How is the data going to arrive? How will the user interact with the data? What's the reduction in human input? How are you measuring success? And what's your iteration plan? So by looking at these, it's pretty straightforward. Those of us in the data world, we do this intuitively every single day. The challenge is

[04:25] **Cameron Stanley:** getting senior leaders, especially those who are very competent, very professional, to understand that your job as a data professional is not to try and replace them. Your job is to make them better, and you make them better by giving them the data that they need, in the time, the format and the capacity that they require in order to make decisions. But there's another problem. That's one decision, and in complex workflows, as we know,

[04:58] **Cameron Stanley:** there are dozens of decisions. The challenge isn't coming up with the right approach; we've got that. It's now how do we get the user community to buy into that approach in order to have them completely digitally transform their entire workflows, so that they can see how data-centric techniques allow them to solve all of those decisions simultaneously and get to real advantage, in my case on the battlefield.

### [05:30-06:40] The process improvement flywheel

[05:30] **Cameron Stanley:** So what we did was, everybody in technology knows the left flywheel quite well: technology development. That's pretty straightforward, right? Standard spiral development process. No one should be surprised by that. What we fail to recognize, usually in the technology development space at least in the department, is that there's a process improvement flywheel that's happening at the same time, ideally. The question isn't how are you improving the process with the technology; it's a question of how do you interlink and couple those two flywheels together

[06:03] **Cameron Stanley:** so that you're delivering technology at the right phase in their process, and they're giving you the operational feedback in the right phase of your process, so that you can have mutual, synergistic improvements in how we approach things. It's not just the technology. It's also the process. The process is clear; that's what we need to be focusing on. And what we found when we looked at the AI in different types of workflows is that the system was wrong. This is Maven Smart System, Palantir's software-as-a-service product that we are deploying across the entire department.

### [06:40-08:52] Maven Smart System demo: from detection to action

[06:40] **Cameron Stanley:** As you can see, it's not just one data feed, it's multiple. Instead of having eight or nine systems for those decision makers to look at every single day in order for them to make decisions, you would then fuse it into a single visualization tool. The single visualization tool allows you to select different types of data, look at different approaches to data, but more importantly, action from the same system that you're trying to develop your workflows around. Once you have a detection that you want to actually move into a targeting workflow, for example, this is what we do.

[07:16] **Cameron Stanley:** Left click, right click, left click, magically it becomes a detection, and that detection then gets moved into a workflow. This is a standard digitized workflow, but I want to walk you through it quickly. You have different types of targets that are identified on the left there; every single column produces a different type of decision-making process. Once you have that decision and you're trying to actually action that process, we now move into COA generation, course of action generation, where we are automatically, by a number of factors,

[07:49] **Cameron Stanley:** trying to identify what the best asset to prosecute a target looks like. Once we've got the different approaches and we select one, we then can move directly into how do we action that target. So we've gone from identifying the target, to now coming up with a course of action, to now actioning that target, all from one system. This is revolutionary. We were having this done in about eight or nine systems, where humans were literally moving detections left and right in order to get to our desired instant [?], in this case,

[08:20] **Cameron Stanley:** actually closing a kill chain. When we started this, it literally took hours to do what you just saw there, and through a number of different deployments we've been able to reduce that time significantly, all because of two things. One, our ability to actually integrate with our customer base directly and have them work with us in order to understand their process and us developing the right technology. But more importantly, connect those disparate systems in a way that's never been done before

### [08:52-10:25] Future goals and mission

[08:52] **Cameron Stanley:** using an abstraction layer called Maven Smart System that connects and interconnects all of those things with the right data approach, the right data ontology and the right data formatting to connect these systems. This is not something that happened overnight. This took seven years to get here, not only from a data connections perspective, but also to connect each of those systems together. So where are we going from here? Obviously, there are many things that we have to accomplish. We're not done yet. And this is the thing that gets me up in the morning as the CDAO of the department.

[09:23] **Cameron Stanley:** Every single tool that I get from my vendors, Palantir especially, updates with time. It's the first time in my career that I have a system that gets better day after day after day, because we are integrated with our customers. We are listening to their feedback, and we're giving them the tools that they ask for, not what some requirements manager asked them to build five years ago. It's literally happening today. And I do this every single day because I care about one thing and one thing only:

[09:55] **Cameron Stanley:** that 18-, 19- or 20-year-old kid who had no choice in where he went or what threat he's facing. Because I want him to win and come home. That's why we do it. Palantir is very helpful in delivering this. Maven Smart System is an incredible system. And yeah, I live my life: no fair fights if I can avoid it. Let's not have fair fights. Our guys win and we come home. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Year the Project Maven story began | 2016 | 00:00 |
| Exercise run with the 18th Airborne Corps | Scarlet Dragon | 02:46 |
| Number of questions in the decision-centric approach | Nine | 03:22 |
| Hours a human might stare at a screen | 16 hours a day | 01:41 |
| Systems previously used for the targeting workflow | About eight or nine | 07:49 |
| Time to close a kill chain before Maven Smart System | Hours | 08:20 |
| Time taken to build the abstraction layer and connections | Seven years | 08:52 |
| Maven Smart System described as | Palantir's software-as-a-service product deployed across the department | 06:03 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:33 | more effective and agree | more effective and agree [?] | low | Likely a misheard word; raw kept and marked |
| 01:09 | algorithm warfare cross-functional team | Algorithmic Warfare Cross-Functional Team | medium | Official name of the team, stated as "algorithmic" at 00:00 |
| 01:09 | uav ped | UAV PED | high | Acronym for UAV processing, exploitation and dissemination |
| 01:41 | got hit at AI | got hit at [?] AI | low | Wording unclear; raw kept and marked |
| 02:14 | Isr ped | ISR PED | high | Acronym casing |
| 02:46 | limiting on | limiting on [?] | low | Wording unclear; raw kept and marked |
| 07:16 | coa | COA | high | Acronym for course of action, which the speaker spells out |
| 07:49 | desired instant | desired instant [?] | low | Likely a misheard word; raw kept and marked |
| 08:52 | CD a | CDAO | high | Chief Digital and Artificial Intelligence Officer, per the video description |
