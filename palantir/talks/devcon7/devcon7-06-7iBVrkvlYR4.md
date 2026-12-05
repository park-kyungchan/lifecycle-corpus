---
event: devcon7
index: 6
video_id: 7iBVrkvlYR4
title: Embedding LLMs at the Edge x HD Hyundai for Sea Trials | DevCon 7
url: https://www.youtube.com/watch?v=7iBVrkvlYR4
duration: 10:25
session_type: code-in-prod
speakers:
  - name: Jinsoo
    role: HD Hyundai
  - name: Greg
    role: Forward deployed engineer at Palantir
products: [Foundry, Ontology, Embedded Ontology, OSDK, Ontology Manager, AIP, Mimesis, Gemma]
organizations: [HD Hyundai, Palantir, Google]
summary: HD Hyundai and Palantir show an offline progressive web app built with the OSDK on Embedded Ontology for ship sea trials, where connectivity is unreliable. The app reads and edits ontology data offline and syncs when reconnected. An open Gemma model downloaded from Foundry runs on-device through WebGPU to transcribe voice, fill forms, and generate titles and comments. The packaging is a Foundry artifact called Mimesis, offered to attendees.
keywords: [edge ai, embedded ontology, osdk, offline, progressive web app, sea trials, hd hyundai, mimesis, gemma, webgpu, on-device llm, ontology sync]
source: palantir/raw/talks/devcon6-7/transcripts/devcon7-06-7iBVrkvlYR4.md
corrections: 6
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Embedding LLMs at the Edge x HD Hyundai for Sea Trials | DevCon 7

## TL;DR
- HD Hyundai is described as the largest shipbuilder in Korea and the world, building more than 100 ships per year; ships must pass sea trials before delivery.
- Sea trials are offshore with connectivity unavailable for days, so the workflow must work offline.
- A progressive web app built with the OSDK on Embedded Ontology reads and writes ontology data offline and syncs on reconnect; peering is enabled per object type in Ontology Manager.
- An open Gemma model downloaded from Foundry runs on-device via WebGPU, transcribing voice, filling form selections, and generating titles and comments.
- The packaging is a Foundry artifact named Mimesis, supporting open transformer-based models small enough for the device, and was offered to all DevCon attendees.

## Outline
1. [00:00-00:23] Introductions
2. [00:23-02:28] Problem: sea trials at HD Hyundai
3. [02:28-05:14] Offline workflow with Embedded Ontology and OSDK
   3.1 [02:28-03:16] Architecture
   3.2 [03:16-04:46] Peering and offline demo
   3.3 [04:46-05:14] Sync
4. [05:14-08:55] Edge AI demo
5. [08:55-10:25] Mimesis and closing

## Transcript

### [00:00-00:23] Introductions
[00:00] **Jinsoo:** Hi everyone. I'm Jinsoo from HD Hyundai.

[00:04] **Greg:** And I'm Greg. I'm currently a forward deployed engineer at Palantir.

[00:08] **Jinsoo:** Today we are going to talk about new capabilities we've been developing at HD Hyundai that allow us to run AI models on your device in an edge environment with Foundry.

### [00:23-02:28] Problem: sea trials at HD Hyundai
[00:23] **Jinsoo:** HD Hyundai is the largest shipbuilder in Korea and in the world. Across our shipyard, we build more than 100 ships every year for both commercial and military customers. Before a customer can take delivery of a ship, it must go through sea trials. This is where we perform final quality checks and make sure the vessel is ready for the ocean and delivery to the customer. These trials are complex. Issues emerge on board, often while the vessel is offshore and disconnected. Today, the shipyard may not see those issues until the vessel returns. And every hour matters. The delivery milestone doesn't move, so lost time must be recovered through compressed schedules, rework, and additional resources.

[01:18] **Jinsoo:** Like we do across our other operations, we want to use Foundry to connect our work to the ontology. That will help us capture test results more reliably and make the information easier to use. Through the ontology, keeping track of sea trials is a valuable part of how we understand our business and operations as we interact with our customers. But sea trials happen offshore. Internet connectivity can be unreliable or unavailable for days at a time. We can't build a workflow that depends on always being online. And we also want to bring AI to the ontology, helping people translate and summarize information and complete reports in a clear, consistent way. So, how do we bring the ontology and useful AI with us, even when we are disconnected?

### [02:28-05:14] Offline workflow with Embedded Ontology and OSDK
[02:28] **Jinsoo:** This is now possible with Palantir's investment in Embedded Ontology infrastructure. The idea is simple: we can build a progressive web app that runs in a browser, works offline, and uses the device that workers already have. The OSDK let us build disconnected workflows on top of the Foundry ontology, bringing that business context into the physical world. While the device is online, it can download the relevant ontology data. When it's offline, users can still read that data and make changes. When the device reconnects, those changes can sync back to Foundry along with updates that happened while the device was offline.

[03:16] **Jinsoo:** In Ontology Manager, we enable peering for the object types we need. This lets the device sync only the relevant changes between the local ontology and Foundry. It's efficient, and we can configure it for the object types our workflow needs. Now we're in the app. We've already selected a ship, and even though this device is offline, we can see relevant information, including past comments. So, we can read ontology data offline. Now, let's create something. Let's say we found damage on a critical part of [transcript incomplete; text between 03:57 and 04:30 missing]

[04:30] **Jinsoo:** I'll save this on the device. The update is recorded in Embedded Ontology even though we don't have a connection right now. Now let's say we are back somewhere with internet access.

[04:46] **Jinsoo:** I will reconnect and sync. The changes we made offline are sent back to Foundry, and we also download any relevant ontology updates that happened while we were disconnected. The app itself is installed directly on the device as a Progressive Web App, so users can open it like any other app and use both the app and its local ontology data offline.

### [05:14-08:55] Edge AI demo
[05:14] **Jinsoo:** That gave us an offline-capable workflow, but it still requires a lot of manual input. Finding the right values from a long list can be tedious, especially on a mobile device. On top of that, sea trials are demanding. Comments are often brief and lack context. Translating, summarizing, and turning them into useful data takes extra work. And because we are in an offline environment, we are still missing one important part of Foundry, AIP. That's where edge AI comes in. I will hand it over to Greg.

[05:55] **Greg:** Great. Thanks, Jinsoo. So, we've seen how the app can read and update the ontology without an internet connection. Now, let's try to add intelligence to the same workflow. What we've done is we've downloaded an open model from Foundry directly onto the device. In this case, we're using Gemma, which is an open model created by Google and hosted by Foundry. I'm going to go ahead, load it into the app, and use it to help us create a report.

[06:23] **Greg:** Let's say I want to create a new report on the same issue that I found using these on-device AI features. I also want to use the model that we've loaded on the device to translate and summarize the issue, and I also want it to help me assign the issue to the right ship part and responsible party. First, I'm going to make sure that the device has the model loaded. What we've already downloaded is the on-device model from Foundry, so all I need to do is load it in the app. Because the app works offline, our OSDK app is built to store the model weights directly on the device. So what we're doing is we're loading the already downloaded model into the device, and we see that WebGPU is available on our device, which is our common substrate for running these models.

[07:07] **Greg:** Now, I'm going to go ahead and create the same report that we did earlier, but with the assistance of voice transcription. I'm going to say a report that may commonly happen on a ship during a sea trial.

[07:23] **Greg:** "The flame sensor tripped unexpectedly in the engine room when switching auxiliary boiler to heavy fuel oil. This is an installation error that can be resolved by replacing the module."

[07:34] **Greg:** This is actually sending the audio that we just took to the model, and it's going to give me two things. The first thing is it's going to give me a transcription of what I've said, which looks pretty accurate. But more importantly, it's going to give me a selection of the form that Jinsoo filled out based off of its inference of the available static and ontology-based selections available to it. So this looks good to me. I'm going to go ahead and hit apply.

[08:02] **Greg:** Now I didn't give the form all the information that it needed, so I'm going to go ahead and fill out the rest of this form. Great. Now, as I approach the end of the form, I'm met with one interesting piece where we need the on-device AI model to give us a descriptive title and additional comment of the issue that we've described. So I'm going to go ahead and generate that as well. This is useful because in many cases, we need a common description of what happened. Great. So this looks good as well. I'm going to go ahead and apply that. And this looks like it's all done. So I'm going to issue that comment in the same way that Jinsoo did earlier. Great. So I think we can switch back to the slides.

### [08:55-10:25] Mimesis and closing
[08:58] **Greg:** Our device runs an open-weight Gemma model directly in the browser, and our device downloads the model weights directly from Foundry, saves them to the device itself, and loads the model into browser memory when needed. We've packaged this behavior into a Foundry artifact, we call it Mimesis, which allows any Foundry OSDK app to do the same, and we're making Mimesis available to all attendees at DevCon today. If you're interested in using it, feel free to find Jinsoo or myself after the session.

[09:28] **Greg:** So, with Mimesis, we're able to extend the Embedded Ontology even further with edge intelligence. You don't just have to run an LLM, either. Mimesis supports all open transformer-based models small enough to run on your device. So you can run anything from classifiers to document extraction directly on your device, as well. You may notice that a couple of DevCons ago we were demonstrating the early versions of Embedded Ontology, but now we can put these workflows into the field seamlessly with the new infrastructure that we at Palantir have built.

[10:02] **Jinsoo:** And with this application, we brought two different pieces together. Our device's intelligence can work directly with the ontology, even when it's offline. That brings the semantic understanding of our business right to the edge, in the hands of each factory or worker at HD Hyundai. Thank you.

[10:23] **Greg:** Yeah, thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Ships built per year | More than 100 | 00:23 |
| Connectivity at sea | Unreliable or unavailable for days | 01:47 |
| On-device model | Open-weight Gemma, via WebGPU | 06:23 |
| Packaging artifact | Mimesis, offered to all DevCon attendees | 09:10 |
| Model support | All open transformer-based models small enough for the device | 09:28 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:00 | Junsu | Jinsoo | low | Greg and later turns say Jinsoo; spelling unverified |
| 04:30 | Jinsoo / Speaker 1 / Speaker 2 | Jinsoo / Greg | high | Speaker labels unified by context |
| 02:28 | embedded ontology | Embedded Ontology | high | Canonical product name |
| 09:10 | Foundry artifact, Mimesis | Mimesis | high | Canonical name |
| 03:57 | damage on a critical part of (cut off) | transcript incomplete marker | high | Raw gap between 03:57 and 04:30 |
| 07:07 | com- may commonly happen | may commonly happen | medium | Stutter repair |
