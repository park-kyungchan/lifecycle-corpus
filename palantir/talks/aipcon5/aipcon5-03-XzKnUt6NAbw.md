---
event: aipcon5
index: 3
video_id: XzKnUt6NAbw
title: "Accelerating Decision Making | National Geospatial-Intelligence Agency at AIPCon 5"
url: https://www.youtube.com/watch?v=XzKnUt6NAbw
duration: 09:27
session_type: keynote
speakers:
  - name: Vice Admiral Frank Whitworth
    role: Representing the National Geospatial-Intelligence Agency (NGA)
products: [Maven Smart System, NGA Maven]
organizations: [National Geospatial-Intelligence Agency, DoD, Joint Requirements Oversight Council, TSA, United States Central Command, United States European Command, United States INDOPACOM, United States SPACECOM]
summary: Vice Admiral Frank Whitworth introduces NGA, its 16,000 people and its role in tasking satellites and turning imagery into understanding. He describes NGA Maven and Maven Smart System, now a program of record and the first software validated by the Joint Requirements Oversight Council. He explains how AI and ML models discover targets and give confidence levels while humans make positive identification decisions. He closes with plans to extend Maven to warning, the GREAT responsible AI training and the AGAIM model accreditation pilot.
keywords: [nga, geospatial intelligence, maven smart system, ai, machine learning, targeting, positive identification, program of record, warning, responsible ai, model accreditation, decision advantage]
source: palantir/raw/talks/aipcon5/aipcon5-03-XzKnUt6NAbw.md
corrections: 7
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Accelerating Decision Making | National Geospatial-Intelligence Agency at AIPCon 5

## TL;DR
- NGA has 16,000 people and says its throughput is higher than any other agency's.
- NGA Maven and Maven Smart System are now a program of record; the speaker says Maven was the first software validated by the Joint Requirements Oversight Council.
- Models run inference on incoming data and discover targets; they render a confidence level, not decisions, and the speaker calls Maven Smart System a tool for decision making, not a decision maker.
- Maven Smart System is used in operational centers such as United States Central Command, European Command, INDOPACOM and SPACECOM, and has been extended beyond target discovery to other parts of the targeting cycle.
- NGA plans to apply the same approach to warning, has adopted GREAT responsible AI training, and has announced a pilot called AGAIM, with levels 1 to 4, to accredit GEOINT AI models.

## Outline
1. [00:05-00:39] Introduction and the three tasks
2. [00:39-02:18] NGA's mission and scale
3. [02:18-03:19] NGA Maven and Maven Smart System
4. [03:19-06:31] Targeting
   4.1 [03:19-04:54] The targeting cycle and positive identification
   4.2 [04:54-05:57] Confidence levels and the scale challenge
   4.3 [05:57-06:31] Where Maven Smart System is used and the full targeting cycle
5. [06:31-09:27] The future
   5.1 [06:31-07:33] Extending to warning
   5.2 [07:33-08:37] Responsible AI: GREAT
   5.3 [08:37-09:27] Model accreditation: AGAIM and closing

## Transcript

### [00:05-00:39] Introduction and the three tasks
[00:05] **Vice Admiral Frank Whitworth:** Thanks team. It's great to be here. Such an honor to be invited to this forum and especially because I'm representing a group of people I'm really, really proud of. 16,000 strong of the National Geospatial Intelligence Agency, which we'll call henceforth NGA. What do we do? Well, for the next eight minutes we're gonna go over three tasks basically. I'm gonna introduce you to NGA. The second task is I'm gonna introduce you to something that helps us with the scale and speed of our job, and that's NGA Maven and, by extension, something called Maven Smart System. And then third, we're gonna talk about the future and the trajectory of AI and ML at NGA. So here we go.

### [00:39-02:18] NGA's mission and scale
[00:39] **Vice Admiral Frank Whitworth:** Task one, NGA. NGA is in charge and is the center of excellence for geospatial intelligence, and what that means is we task, process, exploit and disseminate understanding and through images. Think imagery. Think satellites. We task satellites and then we take all of that data that comes in and we build understanding with accuracy, and it takes people but it also takes some advantages of IT, and that's why it's so exciting to be here with you. So before I go into Maven, let me just go into kind of the scale of the situation that we're facing here. We moved more ones and zeros. Our throughput as an agency is higher than any other agency, and some people might be surprised to hear that, but then again you shouldn't be surprised, because if you've ever taken a high-resolution photo with your phone and then you want to send it and you didn't realize you did that and it just chokes. Try doing that around the world. Try doing that with a constellation of satellites that is ever-growing. It's a good problem to have. So we need an advantage, and we turn to the advantage of artificial intelligence and ML with the advantage of the best of breed and photo interpreters and then imagery interpreters at our station.

### [02:18-03:19] NGA Maven and Maven Smart System
[02:18] **Vice Admiral Frank Whitworth:** Enter Maven. Let's talk about Maven. This is task two. NGA Maven and, by extension, Maven Smart System is now a program of record. It began as a project. It was first meant to build excitement within this sector but also within DoD to see the importance of using AI and ML in imagery interpretation, and it also is the first software to be validated by what we call the Joint Requirements Oversight Council, J-Rock. So this is the real deal, and sometimes there might be a tension, a healthy tension between courage where you want to fail fast and yet stewardship. Because we're dealing with the taxpayers' money. We don't want to pay twice. We will make sure that we're taking the right risk and we're doing it responsibly. You're seeing now a slide loop of some screen captures inherent to NGA Maven and Maven Smart System.

### [03:19-06:31] Targeting
[03:19] **Vice Admiral Frank Whitworth:** The graphical user interface that we use, and it represents one of the things that we do at NGA, which is targeting. We also do warning. We also do safety and navigation. I'll address those in a few minutes, but right now we're going to talk about targeting and the targeting cycle and the efficiencies and the scale and speed that are brought by NGA Maven and Maven Smart System. Targeting. You see words like OODA loop. It's effectively a business process. It begins with objectives and guidance. It moves into target development, and let's just stop there with target development, which involves how to discover the right targets and ensure that you're accurate in your characterization of those targets, and especially when you're talking about what we call positive identification. This is a presidential prerogative. It is the prerogative of the Secretary of Defense. It is the prerogative of a supported commander, a combatant commander, and as a combat support agency, this is immutable for us. It is so important that we get it right. So in target discovery, when you have all that data coming in and you're going to have the same number of eyes ultimately looking at that to ensure that we derive positive identification, it's time to use AI and ML in this graphical user interface known as Maven Smart System, and that's the power of it. So as the data comes in, we have models that have been developed with the assistance of our best of breed experts that run inference on all that data and then discover proper targets. They don't render decisions. They actually render a confidence level, a certainty level that helps that supported commander make that decision. It's really important that you understand that this is a tool for decision making. It's not a decision maker. So what's the scale we're talking about here? Why is this so important? A lot of you may have gone through Global Entry, you've gone through TSA, takes a quick picture of your face and you're really impressed by the identity that is able to establish and you proceed. I wish it were that easy in our business. That's about 80 percent of the field of view when you're talking about your face in that particular sensor. Try this from space. Try this now where you're looking for an object or some sort of a behavior that you need to distinguish that is 100 thousandths of a percent of the field of view. That's the challenge that we have here. And thank goodness we do have our partnership with the commercial sector made manifest in something like Maven Smart System. I don't go into exactly where and how it's being employed in the real world, but I will tell you you'll find it in operational centers like United States Central Command, United States European Command, United States INDOPACOM, United States SPACECOM, and hopefully many others.

[06:31] **Vice Admiral Frank Whitworth:** And that cycle that we talked about, the targeting cycle, it also has things like force application, force execution, and ultimately combat assessment, and it starts over again. And the code is so agile that we're actually able to add those aspects of the targeting cycle, not just target discovery. And that's very powerful.

### [06:31-09:27] The future
[06:31] **Vice Admiral Frank Whitworth:** In the last minute that I have, I want to go over just a few thoughts about the future. So what's important about targeting could also be important when we're talking about our other missions, and warning and the safety of navigation. We intend to take this momentum that we've built with Maven and apply it to a larger construct that is the entirety of warning. This is where you establish a baseline for behaviors and equipment across the world, especially in hot spots where there might be irresponsible things that need to be found. Look for those anomalies, use the same pairing of machine language, machine learning, as well as AI, to ensure that we are triggered as humans to take a second look. Secondly, the responsible application of this particular code for us is something that is very, very important to me and to our agency. So we've adopted already something called GREAT, GEOINT Responsible AI Training. Anyone who touches the code is going to be certified to understand the principles that we hold dear, things like the laws of armed conflict, things like the principle of distinction, ensuring that we have absolutely derived positive identification. Separating combatants from noncombatants, good behaviors from bad behaviors. And then we also have now ventured into an accreditation of models. So when you're dealing with something as important as positive identification, you want to ensure that the model itself is grounded in best practices and good training data. This for us is something that we have announced as a pilot called the Accreditation of GEOINT AI Models, AGAIM, and it will have gradations, AGAIM 1, 2, 3, 4, based on how intense our examination and certification is of the training data, the personnel and the practices. So this is very exciting, but we can't do it alone. That's why I'm here, frankly, to address some of the best and brightest of the commercial sector, and I appreciate the fact that you're taking the time to listen as well. This partnership is tantamount to ensuring that we keep America safe and ready. Thanks for listening.

## Key facts
| Fact | Value | Time |
|---|---|---|
| NGA workforce | 16,000 | 00:05 |
| Length of talk announced | eight minutes, three tasks | 00:05 |
| Maven status | Now a program of record; began as a project | 02:18 |
| Validation | First software validated by the Joint Requirements Oversight Council | 02:18 |
| Face in TSA sensor | About 80 percent of the field of view | 05:27 |
| Object or behavior from space | 100 thousandths of a percent of the field of view | 05:27 |
| Operational centers using Maven Smart System | United States Central Command, European Command, INDOPACOM, SPACECOM | 05:57 |
| Targeting cycle stages named | Objectives and guidance, target development, force application, force execution, combat assessment | 03:51 |
| Responsible AI training | GREAT, GEOINT Responsible AI Training; certifies anyone who touches the code | 07:33 |
| Model accreditation pilot | AGAIM, gradations 1 to 4 | 08:37 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 04:24 | a combat and commander | a combatant commander | medium | Context (supported commander, combat support agency) |
| 05:57 | into pay com | INDOPACOM | high | List of United States combatant commands |
| 05:57 | space com | SPACECOM | high | List of United States combatant commands |
| 07:02 | maybe | Maven | high | Context (momentum built with Maven) |
| 07:33 | great. Geo went responsible A.I. training | GREAT, GEOINT Responsible AI Training | medium | Acronym and term for the program as named in context |
| 08:06 | mops | models | medium | Context (the model itself is grounded in best practices) |
| 08:37 | geo and A.I. models a game | GEOINT AI Models, AGAIM | medium | Acronym for the accreditation pilot, with gradations 1 2 3 4 |
