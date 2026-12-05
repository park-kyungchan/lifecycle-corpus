---
event: devcon5
index: 4
video_id: JDtWhYXHj5k
title: Product Launch: Enterprise Automation | DevCon 5
url: https://www.youtube.com/watch?v=JDtWhYXHj5k
duration: 16:49
session_type: product-launch
speakers:
  - name: Matt Hawes
    role: AIP development team lead
  - name: Vishesh
    role: forward-deployed engineer
products: [Orchestrator, Ontology, AIP Logic, Workflow Builder, OSDK, Workshop, Foundry, AIP, Automate]
organizations: [Commonwealth Care]
summary: Matt Hawes and Vishesh launch Orchestrator, a new execution runtime for long-running, durable, interruptible and traceable functions, along with observability features and an object set watcher for live-reloading OSDK and Workshop applications. They demo a medical payer pre-authorization workflow in which an orchestration agent evaluates payer criteria, asks a human for missing information through an Ontology object, suspends on an await condition, and resumes when a document is uploaded and an approval email arrives. Workflow Builder is then used to show metrics such as P99 duration, model usage and line-by-line log search across executions. Orchestrator is announced as available to try in the build sessions.
keywords: [orchestrator, enterprise automation, long-running execution, durable execution, interruptibility, observability, human-agent collaboration, ontology, aip logic, pre-authorization, await condition, workflow builder]
source: palantir/raw/talks/devcon5/transcripts/devcon5-04-JDtWhYXHj5k.md
corrections: 9
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Enterprise Automation | DevCon 5

## TL;DR
- Orchestrator is announced as a brand-new execution runtime that enables long-running executions of functions, which may last days or months or never complete.
- Orchestrator executions are durable (checkpointed, resuming after failure from where they left off), interruptible (paused for an unbounded time awaiting human input) and traceable (full logs of prompts and responses).
- The demo is a medical payer pre-authorization workflow: an agent checks four payer criteria, finds three satisfied and requests more information for one through a document object in the Ontology.
- An AIP Logic function uses an await condition to suspend execution until an Ontological condition is true (here, extracted document text is not null); it is shut down efficiently if unfulfilled within 5 minutes.
- Workflow Builder shows the automations, actions and functions behind the agent, with metrics such as P99 duration and model usage and line-by-line log search.
- Orchestrator is available to try in the build sessions.

## Outline
1. [00:00-00:46] Introduction and agenda
2. [00:46-02:24] The demo workflow: medical payer pre-authorization
3. [02:24-04:52] What enterprise automation takes
   3.1 [02:24-03:12] Human-agent collaboration and the Ontology as shared substrate
   3.2 [03:12-04:52] Orchestrator: long-running, durable, interruptible, traceable
4. [04:52-11:32] Demo: pre-authorization case and Orchestrator features
   4.1 [04:52-07:07] The billing dashboard and case review
   4.2 [07:07-08:59] Feature one: Ontology as shared substrate
   4.3 [08:59-10:23] Under the hood: AIP Logic function and debugger
   4.4 [10:23-11:32] Feature two: suspend on an Ontological condition
5. [11:32-14:22] Resuming, long-running and durable executions, and the approval
6. [14:22-15:51] Observability in Workflow Builder
7. [15:51-16:49] Recap and availability

## Transcript

### [00:00-00:46] Introduction and agenda
[00:00] **Matt Hawes:** Hello, and welcome everyone to our second product launch session. This one is going to be on enterprise automation, and we're very excited to announce a brand new product capability called Orchestrator. We're also going to be showing some new features around observability and object set watcher, which allows you to build live reloading OSDK and Workshop applications. I'm Matt Hawes, one of the AIP development team leads, and this is Vishesh.

[00:22] **Vishesh:** Hey, I'm Vishesh. I'm a forward-deployed engineer.

[00:24] **Matt Hawes:** So let's chat a little bit about what we're going to cover today. First, I'll give an overview of the workflow we plan to show. This workflow is going to give a reason why we need some of these features that we're building. I'll talk about why we need those features, what it takes. I'll then introduce the features before we move to a demonstration, and then I'll try to leave some time at the end for questions.

### [00:46-02:24] The demo workflow: medical payer pre-authorization
[00:46] **Matt Hawes:** So, what's the demo? The demo today is a medical payer pre-authorization workflow. Probably most Americans here are familiar with this, but for British people and other international folks who are maybe not familiar, the way it works in the US, if you need to get a medical procedure, is you go to a hospital and you might have some tests, and then somebody in the medical billing department has to determine what's your insurer, who should pay for this: auto, Medicare, Medicaid, private health insurance. For each insurer, there are different criteria saying whether or not the person is able to get this procedure due to medical necessity.

[01:18] This is a pretty human-driven process. The human in the billing department has to go through all of this, and then once they've collected together your clinical notes, they will either call up or send an email to the insurance company to get a pre-approval for the procedure. You should watch out later today: we're going to show a very cool demo about how we can do voice agent automation for that part of the workflow. Today, we're going to be showing it via the email process.

[01:40] I've demonstrated this here as if it's a pretty linear process, but in reality, it's a many-fibrillated [?] process with lots of different decision points. You have to actually have someone making a determination, and that's why we need AI here. We need to make a determination based on the information available. It can't just be a rote deterministic process.

[02:02] So this is what we're seeking to automate. The other thing I want to highlight is that this is just one workflow within a much wider corpus of interconnected workflows across the entirety of the business. It's necessary to have those different workflows, those different automations, either humans or agents in those organizations, communicating with one another, and we're going to see that in the demonstration.

### [02:24-04:52] What enterprise automation takes
[02:24] **Matt Hawes:** Given that that's the goal, what does it take to achieve this goal of enterprise automation? From what I've seen, from working with you and from our customers, it takes two main themes. The first thing is human-agent collaboration. If you imagine a payer authorization workflow, there are some things that AI is just not going to be able to do, probably never going to be able to do. It can't give you a CT scan. It's not going to be able to pick up a document, read the notes, and type them in and clarify. [02:51] We're going to need some kind of human-agent collaboration, and because we need that collaboration, we need a shared substrate for executing that collaboration. That shared substrate, as Akshay was saying, is the Ontology. The reason why we need Ontologies is that we want to encode opinion around how those agents and humans collaborate, and we'll see that in the demo.

[03:12] The second thing it takes is a brand-new execution runtime that we are announcing and calling Orchestrator. You may remember, if you were at the last DevCon, they announced we started building that, and it's now available for you to use in the sessions, and we're walking through that capability today.

[03:28] So, what is Orchestrator, and why do we need it? First off, Orchestrator enables long-running executions of functions. A payer pre-authorization workflow doesn't take 2 minutes, doesn't take 10 minutes; it might take days, it might take months, it might even never complete if the case gets abandoned. So we need to be able to have potentially unbounded executions. Additionally, if they're going to be unbounded, they need to be durable. What does this mean? It means they need to be checkpointed. It's not acceptable to start right from the beginning of a process again just because we weren't able to get enough tokens for a particular model. We need to resume after failure from exactly where we left off, and that is another capability.

[04:07] Interruptibility is the third capability of Orchestrator we're showing today. What I mean by that is, in order to enable human-agent collaboration, we need the ability to pause an execution for a provisionally unbounded amount of time waiting for that human input.

[04:24] Finally, if we're going to have tens of thousands or hundreds of thousands of agents executing millions of executions, we need a way of looking at that. As developers, we need to be able to go in and say, "Okay, this one line of this prompt made the LLM do this, and I need to fix that." Having that full traceability, as you'll see in the demo in a moment, is absolutely essential.

[04:48] With those as the features that we plan on showing, I'm now going to hand over to Vishesh to walk through the demonstration of these features. If we can go to the demo. Thank you.

### [04:52-07:07] Demo: the billing dashboard and case review
[04:52] **Vishesh:** Awesome. I'm going to take on the role of a member of the hospital billing department, and I see in my dashboard I have a bunch of pre-authorization cases where a patient needs some sort of procedure that needs to be authorized by their insurance company, or the payer. I've already gone ahead and kicked off batch execution of the agent on all of these active cases. Typically, this would be kicked off via an Automate or an automation when a new case arrives, but for the purpose of this demo, I've kicked off that execution via an action.

[05:25] We see here that the cases are changing in their status. Some of the cases are moving into the "agent needs info" status. Let's open one of these cases up. I'll click on this case. [05:38] Immediately, I'm able to see a high-level overview of the case. I see who the case is about, Catherine Blake. I see who her payer is, who her ordering provider is, as well as a quick clinical summary. Catherine is a 59-year-old female with a left rotator cuff tear, and she needs an arthroscopic rotator cuff repair.

[05:57] If I scroll down, I can also see all of the clinical documents that the hospital has curated for this case, whether it be radiology reports of the MRI or physical therapy notes. I also see that for these PDFs, a different agent has already gone in and summarized these documents and pulled out the relevant information that'll be required to address whether the criteria that the payer has set are met. Ordinarily, if I was a member of the billing staff, I would have to sift through all these different PDF documents, figure out whether they satisfy these different criteria, and summarize and organize in that manner. But the agent has already done that for me.

[06:35] Also, if I scroll up, I see that the payer, Commonwealth Care, has set four criteria that they require for arthroscopic rotator cuff repair. The agent has gone in and said that three of these criteria are satisfied by the documentation that's provided. However, for one of those criteria, the agent has come back and said that it needs more information. That's why at the top in the case progress screen, we're able to see that the agent needs more information, and it's pulsing here waiting for that information to be provided by the human.

### [07:07-08:59] Feature one: the Ontology as shared substrate
[07:07] **Matt Hawes:** This is actually a great point to point out the first feature I want to highlight of Orchestrator, which is the ability to use the Ontology as that shared substrate. If we scroll down to where the agent is requesting more information, it's a highly specific request. You may have worked with chat agents where it's just a text box. Instead, what the agent has done here is create an object to be filled in with exactly the information that it needs. In this case, a document. Another example it could do is perhaps there's an existing document, but it's blurry or it needs clarification on some strange, anachronistic medical verbiage or something like that. The Ontology is how you're able to encode opinion around exactly the information that should pass between the human and the agent, and it allows us to build extremely rich UIs from what behind the scenes is a non-deterministic string-producing agent. I think that's a pretty exciting capability of Orchestrator, and I think we're going to fill that information in right now.

[08:04] **Vishesh:** Yep, exactly. If you see here, the missing information that the agent is requesting is a response to this corticosteroid injection. It's asking for the injection records for this patient. Typically, as a member of the billing staff, I would have to reach out to a different department in the hospital to retrieve those records. But for the purpose of this demo, I have the document ready to upload.

[08:26] I'll go ahead and do that. Once I click and upload this document, a different agent will come in and summarize and extract the relevant information it needs to make that determination on whether this document will satisfy the criteria. While that agent is doing its thing, I'm going to move to a different screen to dive deeper under the hood and show you how this orchestration was built. How was this agent constructed using AIP Logic? I'll upload this document, and it'll begin parsing, but in the meantime, I'll move over to the debugger, the actual logic function debugger.

### [08:59-10:23] Under the hood: AIP Logic function and debugger
[08:59] **Vishesh:** On this screen, I'm able to see a live stream of all the edits and all the different things going on behind the scenes that the logic function is thinking about to analyze this case. I see here that it's pulsing, awaiting some object condition. To go even further, I'm going to show you how this logic function was built.

[09:18] I'll go back to the editor. How this works is, first, we're gathering a bunch of metadata: information about the patient, who the payer is for this patient, what treatment the patient needs, what the requirements are, what the different criteria are. But the crux of the logic happens in this for loop. For each of the criteria that the payer requires for a treatment, we make a call to the LLM. We ask, "Hey, for this criterion, is it approved, denied, or do you need more information, based on the documentation that the hospital has curated?" If the LLM says that it needs more info, we enter this conditional [10:00] where an agent action is written back to the Ontology, where the agent says, "Hey, I need more information," and the status of the case is updated. We also then hit this await condition that we saw in the debugger, where the agent is saying, "I'm not going to proceed. I'm going to suspend execution until the extracted text from that document that was uploaded by the human is not null."

### [10:23-11:32] Feature two: suspend on an Ontological condition
[10:23] **Matt Hawes:** This is a great point to point out the second feature, and actually the feature of Orchestrator I am most excited about, which is the ability to suspend execution on some Ontological condition. As Vishesh was saying, what we're doing here is suspending, and that's exactly what was powering the application a moment ago where we were awaiting further input, and that input is that the extracted text from the document is present, that is, not null. The reason why I care about this so much is that I believe it's an incredibly flexible primitive for building that human-agent collaboration.

[10:52] Normally, if you're trying to build some kind of suspension like this, you have to think about state machines, you have to think about queues, you might have to set up Kafka, you might have to do a whole bunch of complicated engineering behind the scenes. But here with the await condition, I can just express what I want to happen. I want to pause until this thing becomes true. I don't have to worry about it consuming resources in the background. It's going to efficiently shut that down if it's not been fulfilled within 5 minutes. And I can exactly express what I want my agent to do. This is much more flexible than a simple text-based agent that is just waiting for you to type another message. So I'm very excited about this, and this is the second feature of Orchestrator we're showing today.

### [11:32-14:22] Resuming, long-running and durable executions, and the approval
[11:32] **Vishesh:** Great. Now if I go back to that debugger to see the live execution of the agent, I'm able to see that it got past that await block. And in

[12:35] **Matt Hawes:** While Vishesh is typing up the reply to that, I want to highlight the third and fourth features of Orchestrator, which are a little bit difficult to see in a UI because they're deep infrastructural capabilities, but I think this point in the demo highlights their existence and their necessity, which is the ability to have long-running and durable executions. Emails, I don't know about you, take me a while to respond to, might even take me a few weeks to respond to. The execution that's sitting behind this, that's waiting for the email to come back, can't simply fail after some kind of timeout. I need to wait a provisionally unbounded amount of time for this email to come in, and if the email processing failed, it would be totally unacceptable to go back to the start of the process, require me to re-upload the document and resume the prior authorization flow. I think this highlights the third and fourth features of Orchestrator.

[13:21] **Vishesh:** Yep, and we're leveraging event listeners here, so that the emails are streamed in real time directly back to Foundry. If I go back to the app, I'm able to see that the agent has now received an inbound communication, which is that the case has been approved. If I scroll up, I can also see that the agent has changed the status of the case from Sent to Payer to Approved, and we're able to ensure that Catherine is able to receive the arthroscopic rotator cuff repair. Now, zooming out, I just want to recap what we've shown here. In a quite complex workflow of medical prior authorization, we can have AI be the orchestration layer of the workflow. That means an orchestration agent that's able to evaluate criteria, await human and external system input, and team up with smaller subagents that extract information from emails or from documents, is able to automate an enterprise workflow. Now, I'll hand it back to Matt, who's going to talk about how to handle these things at scale.

### [14:22-15:51] Observability in Workflow Builder
[14:22] **Matt Hawes:** Thanks. We're now going to open up the Workflow Builder that sits behind this to see a little bit about what sits behind the scenes. This shows me all of the automations, actions, functions, and so on that sit behind the agent. We can see, as Vishesh was saying, we've got the main agent here, and then we've got the ability to parse the email as it is received from the inbound inbox. I can come in here and try to figure out how long this has been running on average. What's the P99 of duration? What does my model usage look like? It looks a little bit spiky here, because as we were building this, we were testing out different models. This should help you figure out whether your token usage is increasing or decreasing, and how much money you're spending on this.

[15:20] Additionally, I can come in here and granularly search through the logs. If someone tells me that there's a particular case that didn't go very well or the LLM did something strange, I might need to go in and find all the relevant logs for that particular execution and granularly figure out what the exact LLM requests and responses were that were sent back, how long they took, and exactly what prompts, on a line-by-line level. I think this is absolutely essential if we're going to be debugging millions of these executions and looking for that needle in the haystack to figure out what went wrong in a particular execution that could have lasted months in duration.

### [15:44-16:49] Recap and availability
[15:44] **Matt Hawes:** With that, I'd like to go back to the slides, recap what we've achieved, and maybe have time for some questions.

[15:51] I talked a little bit about what it takes, and I think we've shown a lot of why it requires human-agent collaboration in this process. We then also spoke about that execution runtime, why it's necessary for it to be long-running, why it needs to be durable, and how we can use interruptibility to enable human-agent teaming on problems and even agent-agent teaming. You may not have noticed, but when we uploaded that email, it was parsed by an agent, and that agent wrote to the Ontology, which then triggered the other agent to continue.

[16:21] Finally, observability: showing how it's possible to manage an enormous system of complex automations by using some of the infrastructure that's now available.

[16:33] With that, I also would like to announce that Orchestrator is available for you to try in the build sessions. If you would like to try some of these features, come say hi to me and Vishesh and we can help get you set up. I'm very excited to be announcing this. Thank you very much for your time.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Session | Second product launch session, on enterprise automation | 00:00 |
| New capability | Orchestrator, available to try in the build sessions | 00:00, 16:33 |
| Other features shown | Observability and object set watcher for live-reloading OSDK and Workshop applications | 00:00 |
| Demo workflow | Medical payer pre-authorization | 00:46 |
| Patient case | Catherine Blake, 59-year-old female, left rotator cuff tear, arthroscopic rotator cuff repair | 05:38 |
| Payer criteria | Commonwealth Care sets four criteria; three satisfied, one needs more information | 06:35 |
| Orchestrator properties | Long-running, durable (checkpointed), interruptible, traceable | 03:28 |
| Await condition timeout behavior | Shut down efficiently if not fulfilled within 5 minutes | 10:52 |
| Scale referenced | Tens or hundreds of thousands of agents, millions of executions | 04:24 |
| Metrics shown in Workflow Builder | P99 duration, model usage, token usage and cost, line-by-line logs | 14:22 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:18 | Matt Hawes (speaker unlabeled; later labeled Speaker 1 and "Tom") | Matt Hawes | high | Self-introduction at 00:18; other labels were transcription errors |
| 10:33 | Vishay | Vishesh | high | Matches self-introduction at 00:22 |
| 05:00 | automade | Automate | medium | Context: kicked off via an automation when a case arrives |
| 10:52 | text-eight-based | text-based | high | ASR error |
| 15:20 | Tom (speaker label) | Matt Hawes | high | Same voice and content as Matt Hawes; no Tom introduced |
| 01:40 | many-fibrillated | many-fibrillated [?] | low | Unclear word; kept as heard |
| 00:00 | OSDK, and workshop applications | OSDK and Workshop applications | high | Canonical names |
| 11:32-12:35 | Source text breaks off at "And in" and resumes at 12:35 | Gap preserved, nothing added | medium | Chunk boundary lost the segment between 11:32 and 12:35 (the reply being typed) |
| 03:50, 07:40 | Overlapping duplicated lines | Merged to one copy | high | Chunk-overlap duplicates |
