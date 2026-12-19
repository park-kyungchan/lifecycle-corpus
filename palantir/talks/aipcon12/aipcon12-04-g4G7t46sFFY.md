---
event: aipcon12
index: 4
video_id: g4G7t46sFFY
title: "How AIP Helps Run AIPCon | In the Spotlight at AIPCon 12"
url: https://www.youtube.com/watch?v=g4G7t46sFFY
duration: 05:40
session_type: interview
speakers:
  - name: "Chad Wahlquist"
    role: "Architect, Palantir"
  - name: "Jason Gray"
    role: "BD Operations Analyst, Palantir"
products: [AIP, Workshop, Ontology]
organizations: [Palantir]
summary: "Jason Gray describes building internal Palantir operational apps—from catering to workplace ops to running AIPCon itself—using Workshop and AIP FDE as a non-traditional builder."
keywords: [aipcon, workshop, aip fde, internal operations, single source of truth, ontology]
source: palantir/raw/talks/aipcon12/aipcon12-04-g4G7t46sFFY.md
corrections: 0
transcript_source: gemini-video
writer_model: gemini-3-flash-preview
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# How AIP Helps Run AIPCon | In the Spotlight at AIPCon 12

## TL;DR
- Jason Gray describes building internal Palantir operational apps—from catering to workplace ops to running AIPCon itself—using Workshop and AIP FDE as a non-traditional builder.

## Outline
1. [00:00-05:40] Full session transcript (audio + visual slides)

## Transcript

### [00:00-05:40] Full session

[00:00]
**Chad Wahlquist (Architect):** Jason, thank you for joining me. I love your story because as an autodidact myself and like teaching me all these things, I think you coming from a non-technical background. So maybe you could just talk about your journey because you started off on a line cook at Palantir 12 years ago?

[00:27]
**Jason Gray (BD Operations Analyst):** Yep. I've been here for 12 years now. Yeah, originally came as a line cook working in kitchen ops back in the day in the Shire when Palantir first started. But eventually just kind of, you know, progressed through the program and had opportunities to try new things. I think that's, you know, a consistent theme across Palantir is like they let the best people cook. You know, if they see you're competent, they're going to give you opportunity. And so I kind of just kept saying yes to everything.

[00:51]
**Chad Wahlquist:** How did you get started into the AIPCon world and what has that been like?

**Jason Gray:** I was the head of workplace ops in Palo Alto at the time when we originally brought FoundryCon to the office. And so it was just a tactical thing where I was working with the conference team of, you know, hey, we need to set up the space to do this thing. Like, how do we make it happen?

[01:09]
**Chad Wahlquist:** AIPCon is quite complicated to put on because everyone has a customized schedule. There's all of these things are dependent on upstream and downstream things happening and stuff happens in the real world. One of the questions that I get all the time is like, does Palantir run on Palantir? Absolutely. And like all of AIPCon runs on AIP. Maybe you can give us a little view into what does that look like?

[01:30]
**Jason Gray:** It actually starts back when I was in the kitchen and we built out a platform to manage all of our kitchenettes and catering. And that was done very manually. We literally had a Fusion sheet where we were manually entering tables, we were weighing pans every single day. So it started there where it was literally like learning to build from scratch. My next kind of step then was I built a platform that our workplace ops team uses to manage all of our internal operations there for seating and for badging and again, kind of again, the day-to-day operations of the offices as well as like our real estate footprint.

[02:03]
I obviously had some help internally learning how to use some of these things, but building in Workshop and building these different apps and everything and, you know, again, learning how to write some very basic functions. Still struggle with that today. Thank God, you know, we have LLMs to help support that. And now because we have AIP-fde, I can now put all those thoughts, again, being an operational expert, that's really where I excel. I can say, hey, this would be really cool, this would help me operate at a much higher level, and it can make it real for me. And you know, again, where I lack maybe the technical skill to build it from scratch, we can work together to then build this thing and then unlock the power of the platform.

[02:37]
The hardest part is what is that single source of truth? And the problem we were running into is we had all these different systems that we were trying to track all these different pieces in: content, attendee management, design, all these different pieces, and none of them spoke to each other. And so there's this constant juggling of us having to update things in four different places, which made everything just slow down.

[02:55]
I think that's what really sets AIPCon apart from other conferences is we're really trying to curate that like really high-level, high-touch, making people feel special. Very similar to the theme we talked about last AIPCon is the concept of FDE is really that French waiter, that really high level of service.

[03:11]
[VISUAL @ 03:11]
A software dashboard titled "AIPCon 12" is shown.
Tabs: Overview, Behavioral Schedule, Keynotes, Room Info, Chef's Table, In the Field, Bunker Personnel.
Sub-tabs: Overview, Keynotes, Breakout Sessions, Internal Design, External Design.
Table: Keynote Overview.
Columns: #, Keynote, Program Coordinator, Operations Lead, Upload Topic, Content Status, Booking.
Rows show various keynote sessions (e.g., Keynote 7 - Arvato Financial, Keynote 8 - Telenav Retail) with assigned personnel (e.g., Iryna Sulzen, Lewis Gray) and status (e.g., Confirmed, Pending).

[03:12]
**Chad Wahlquist:** And so I hear that you built a lot of this. You're not technical, you don't have an engineering background, which is my favorite thing because I always say the best builders in Palantir are actually the domain experts and like you're the expert in AIPCon. So how did you build this?

[03:24]
**Jason Gray:** I came at it from a very operational standpoint. Sasha, you know, who runs this whole thing, loves to throw these crazy challenges at us. One example is one time she's like, hey, let's get an airplane. You know, we were working with Archer. They had this show plane that they wanted to get and she was like, how do we do this? So, you know, we were about to have an airplane on a parking garage in the middle of downtown Palo Alto. So it's like we find a way to make the thing happen.

[03:46]
[VISUAL @ 03:46]
Dashboard: Design Assets.
Table columns: Location, Deadline for Initial Review, Asset Type, Design Status, Feedback, Source reference, Current Files.
Rows:
- Badges (11/10/2023, Physical, Approved, "Love it, keep it as is")
- Lanyard (11/10/2023, Physical, Approved)
- Q1 thank you cards (11/10/2023, Physical, Approved)
- Q2 thank you cards (11/10/2023, Physical, Approved)
- Car Front (11/10/2023, Physical, Approved)
- Wayfinding - Digital (11/10/2023, Digital, Approved, "Love it, keep it as is")

[03:48]
**Jason Gray:** What's the technology that's going to enable me so that I can again focus on getting that airplane on the garage, not chasing all the different aspects of emailing back and forth and, you know, chasing attendee details and things like that. And working with AIP-fde, you know, I was able to build that out. I could, you know, write really clear succinct prompts of this is what I want to be able to do and iterate from there.

[03:57]
[VISUAL @ 03:57]
Dashboard: Hotels.
Tabs: Sunday Hotel, Internal Rooming List, External Rooming List.
Table columns: Attendee, Hotel, Check-in, Check-out, Confirmation #, Reviewed, Kit Email, Driving details.
Rows show attendee names (e.g., Ashley, Ben, Catherine) assigned to "Cloudberry Lodge 1" or "Cloudberry Lodge 2" with specific check-in/out dates in December 2023.

[04:05]
[VISUAL @ 04:05]
Dashboard: Transportation.
Tabs: Drivers, Duty Shifts, SUV Pickups, Driving Schedule, Guide.
Table: Duty Shifts.
Columns: Date, Shift, VSA, Status.
Table: Driver Roster.
Columns: Driver, Provider, Primary POC, Active.
Table: Vehicles.
Columns: Vehicle, Type, Status.
Rows show Sprinter vans and drivers (e.g., Aaron Mitchell, Gabriel Finch) with scheduled shifts.

[04:05]
**Jason Gray:** Having the ontology is really important because each attendee has their own object. And so there may be different event objects, right? So they may have come in June, now they're, you know, here again in December. And so we're able to look at that historical context and see, hey, do we have this information from them? Hopefully making their lives a little bit easier. But again, we're compounding this information and knowledge over time. Our system is getting stronger, we are getting stronger.

[04:26]
**Chad Wahlquist:** This is the 12th AIPCon. You've seen a thing or two on the ground, battle scars I'm sure. What are some fun ways you've seen AIP really come through for you?

[04:34]
**Jason Gray:** I think a great example is we had our, you know, AIPCon 9 in March and we had a great venue. The day before the event, it was 70 degrees, sunny, beautiful. The next morning we wake up, the skies are cloudy, we're watching the weather. It progressively goes from, you know, a little bit hazy and cloudy to rain to hail to actual snow. And so it snowed and half the event was actually outside. And so we had to pivot very quickly to figure out, okay, how are we still going to execute this event? People were already arriving or already on site.

[05:05]
[VISUAL @ 05:05]
Dashboard: Internal Design.
Table: Power Technologies.
Columns: Asset Type, Design Status, Feedback, Files & History.
Rows:
- Logo Loop (Motion, Approved)
- Countdown Clock - In the Spotlight (Motion, Approved)
- All Hold (Static, Approved)
- Transition - Left (Motion, Approved)
- Transition - Right (Motion, Approved)
- Transition - Center (Motion, Approved)
- The Code - Screen Hold (Static, Approved)

[05:06]
**Jason Gray:** Because we had the platform behind us to support us, we're able to redo agendas, we're able to communicate this out to people, we're able to move sessions around, we're able to get the content in the right places at the right time. You know, we were literally running around grabbing blankets, we were getting hot chocolate. Honestly, I've gotten a lot of feedback from customers that were there that said it was obviously a little bit insane, the weather was not ideal, but as far as like the conversations I had and the substance of what happened there, it was one of the most impactful AIPCons they've ever come to.

[05:30]
[Outro Graphics]

## Key facts
- Transcribed directly from public YouTube video via Vertex AI Gemini (`ap-yt-transcribe`, `gemini-3-flash-preview`, `fps=0.2`, `medium`).

## Corrections log
- None (raw multimodal transcript preserved verbatim; `[VISUAL @ MM:SS]` tags retained).
