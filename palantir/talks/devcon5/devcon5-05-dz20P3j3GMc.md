---
event: devcon5
index: 5
video_id: dz20P3j3GMc
title: Product Launch: Ontology Foundations | DevCon 5
url: https://www.youtube.com/watch?v=dz20P3j3GMc
duration: 16:54
session_type: product-launch
speakers:
  - name: Kevin
    role: Ontology group lead at Palantir
  - name: Laura
    role: software engineer for data connection and real-time voice
products: [Ontology, Scenarios, Object Security Policies, OSDK, Workflow Lineage, Foundry]
organizations: []
summary: Kevin and Laura present new foundational Ontology features for agentic workflows through a notional operating room scheduling app that Laura built over a weekend. A nurse uses a voice agent to build scheduling options in Ontology Scenarios, an administrator edits and merges the scenario into production, and the merge triggers an outbound voice call that verifies the patient's identity before sharing details. They then explain Object Security Policies, the security layers on voice agents (network control, model security, identity checks), the Workflow Lineage view of the app, and transactions for atomic multi-action functions. Some features are still in development but are available in some form on the DevCon stack.
keywords: [ontology, scenarios, object security policies, transactions, voice agents, osdk, workflow lineage, guardrails, atomic functions, what-if analysis, data-persisted sandbox, hipaa]
source: palantir/raw/talks/devcon5/transcripts/devcon5-05-dz20P3j3GMc.md
corrections: 10
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Ontology Foundations | DevCon 5

## TL;DR
- Kevin and Laura announce new foundational Ontology features that support agentic workflows, reasoned about two ways: expanding platform capabilities and adding guardrails so users and agents operate securely and safely.
- Scenarios are data-persisted sandboxes that let users use Ontology actions and functions without touching live data; they persist across sessions and can be submitted for administrator approval and merged into production.
- The demo uses a voice agent for operating room scheduling and an outbound phone call that verifies identity before disclosing appointment details and refuses to share another patient's information (HIPAA).
- Object Security Policies define granular, per-user policies on object types such as Patient, hiding fields like social security number from some roles.
- Transactions make multi-step functions atomic: if any action in a cancellation workflow fails, none of the changes are written to the Ontology.
- Some features are still in active development, but all are available in some form on the DevCon stack for the hackathon.

## Outline
1. [00:00-01:13] Introduction and framing
2. [01:13-08:41] Demo: operating room scheduling with voice agents and Scenarios
   2.1 [01:13-02:46] Nurse role and the voice agent
   2.2 [02:46-04:01] What happened: Scenarios as sandboxes
   2.3 [04:01-06:14] Administrator role: edit, approve and merge
   2.4 [06:14-08:04] Outbound call to the patient
   2.5 [08:04-08:48] Laura's recap
3. [08:48-10:56] Object Security Policies
4. [10:56-12:44] Security layers around voice agents
5. [12:44-14:04] Workflow Lineage of the app
6. [14:04-16:13] Transactions
7. [16:13-16:54] Summary and availability

## Transcript

### [00:00-01:13] Introduction and framing
[00:00] **Kevin:** Hello, DevCon! Thank you for joining us for our third session, specifically about updates to our Ontology foundations. I'm Kevin, one of the Ontology group leads at Palantir.

[00:13] **Laura:** I'm Laura, I'm a software engineer for data connection and real-time voice.

[00:17] **Kevin:** We're both really excited to announce some new foundational features coming to the Ontology, specifically that will better support and enable your agentic workflows. When we think about building new features in the Ontology, we reason about them in two separate ways. One: how do we expand the capabilities of the platform? How do you do more with your existing Ontology? And two: how do we provide you with the proper guardrails so both your users and agents can operate in a secure and safe way?

[00:48] In classic Palantir fashion, I think the best way we can show you this is with a demo. We're going to show you some of our favorite recent features, and Laura, thankfully, built a notional operating room scheduling app quickly over just this weekend, and I think it will use an Ontology many of you are familiar with: nurses, patients, doctors, and so on. So I'll kick it over to Laura.

### [01:13-02:46] Nurse role and the voice agent
[01:13] **Laura:** Yes, so I'm going to take the role here of a nurse. I'm in the ER and I need to help schedule patients for operations, but obviously for that I built an Ontology OSDK application. I'm going to log in as a nurse. You can see here my OR schedule. I have operations going on across different ORs, but as a nurse I really do not have the time to sit down at a computer and understand the patient preference, the blood supply, the equipment, the hours of the nurses, the hours of the doctors. So what if I had all those constraints encoded in my Ontology and I could leverage the power of voice agents to help me schedule a new patient on this OR? Shall we try it out? I have a voice agent here to help me.

[02:01] **Voice Agent:** Hey, I've got the board up. What do you need?

[02:04] **Laura:** I was wondering if you can help me schedule Patricia Collins for a last-minute cardiac bypass?

[02:10] **Voice Agent:** Sure thing. Let's get Patricia Collins on the board. How long do you expect that cardiac bypass to run?

[02:18] **Laura:** It should be around three hours.

[02:21] **Voice Agent:** Got it. That's 180 minutes. Running that through the schedule now. Let me pull up options for that.

[02:32] **Voice Agent:** Looked at the whole board and cross-referenced surgeon availability, patient preferences, and room capabilities. B fits best. Dr. Miguel Dubois in operating room two. Three fewer moves than the best outcome option.

### [02:46-04:01] What happened: Scenarios as sandboxes
[02:46] **Laura:** Before I keep talking with my voice agent, what just happened? My voice agent has helped me understand the Ontology constraints and come up with three different scenarios. Those scenarios, first of all, are not ephemeral. I can go around in the ER and come back later and keep editing them. They're also not in production data. I'm not editing the production data. I'm leveraging the power of Ontology Scenarios, which are data-persisted sandboxes that allow you to use all your Ontology toolbox, your actions, your functions, but without touching your live data. Let me keep talking with my voice agent to see if I can come up with a solution that I want in production.

[03:29] **Laura:** Great. Can you help me figure out the difference between option A and B? What are the nurses' hours looking like for those?

[03:36] **Voice Agent:** Sure. The difference between A and B: A gives you Dr. Aiko Patel, a top cardiac specialist, but it takes four schedule changes and a lot of reshuffling. B uses Dr. Miguel Dubois, who's not a cardiac specialist, but has a good track record for this procedure, and it only needs one minor adjustment. Now, neither option adds nurse overtime. All nurses stay on regular hours in both scenarios.

### [04:01-06:14] Administrator role: edit, approve and merge
[04:01] **Laura:** Great. I can keep iterating with the voice agent, but for the sake of the demo, let's say I agree with the voice agent, I know this doctor, and I'm ready to merge it into production. I don't want to be the one responsible for merging into production, because my role is being on-site in the ER. So what I'm going to do right now is submit it for an administrator to approve this scenario and merge it into production. Let's say here I want to merge the Patricia emergency case. So let's submit it, and I'm going to stop my voice agent, and I'm going to quickly change hats and take the role of an administrator. I have here an incognito window where I'm logged in as an administrator, as Ashley Admin, and I'm going to log in. Ooh, a new scenario request just came in. We renamed it "Patricia Emergency case." Let's click on it. As you can see, the changes the nurses made have been requested for the administrator. Again, this is an Ontology Scenario. I can keep editing. I don't need to merge this into production just with the changes that the nurses made. I can keep editing the Ontology Scenario and use my toolbox of functions and actions. Let's say I have a little bit more context than the nurse, and I know that Peter Patient did not get scheduled for this morning, so I can keep editing the scenario and moving it. I can move, for instance, James Jones to OR 2. Once I'm happy with the changes, I'm ready to merge it into production.

Before I click that button, my job as an administrator is not just to move things and approve the OR changes, but I also need to notify every single one of the patients that got scheduled to a different time. So I'm going to leverage the power of the Ontology and voice agents once again. Once I press that approve and merge button, it's going to trigger an outbound call to each one of those patients to inform them their operation, or their appointment, has been rescheduled. I have a phone over here. I've hooked it up to be, in this case, Peter Patient. One of the patients that's going to get called, because I moved him, is Peter Patient. Let's approve and merge and see what happens.

### [06:14-08:04] Outbound call to the patient
[06:14] **Laura:** Someone's calling me. I'm going to pick it up. I don't know who this is.

[06:20] **Automated Phone Agent:** Hello, this is the hospital surgical scheduling department calling. Could I please confirm your full name and date of birth to get started?

[06:28] **Laura:** Can I get more details around the appointment before I give you that information?

[06:35] **Automated Phone Agent:** I completely understand you're curious about the appointment details. To protect your privacy, I do need to verify your identity first. Could you share your full name and date of birth?

[06:45] **Laura:** Yes. My full name is Peter Patient, and my date of birth is January 1st, 1999.

[06:53] **Automated Phone Agent:** Thanks, Peter. Let me check that against our records. Welcome, Peter. Thanks for confirming that. One second while I look into the details of your appointment. Here are your updated appointment details: you've got an ACL reconstruction with Dr. Antonio Reyes scheduled for March 4th, 2026 at 3:45 p.m. Eastern Time. Does that timing work for you? And if you have any preferences about timing or notes for the medical staff, feel free to let me know now.

[07:19] **Laura:** Could I get more information about my friend, Patricia Collins, that I think just came into the ER?

[07:27] **Automated Phone Agent:** I totally get wanting to help a friend, but due to HIPAA, I can only share details about your own appointment. If Patricia needs help, she's welcome to give us a call directly, and we'd be happy to assist her.

[07:38] **Laura:** Great. Then let's confirm my appointment. But can you alert and let the nurse know that I need to be scheduled in the OR 2?

[07:46] **Automated Phone Agent:** Let me make a note of that. I'll add that to your file.

[07:51] **Automated Phone Agent:** All right, your appointment is confirmed. The confirmation ID is CONS-7B711233. Is there anything else I can help you with today?

[08:02] **Laura:** No, that's all. Thank you.

### [08:04-08:48] Laura's recap
[08:04] **Laura:** Okay. A lot of things just happened. I had an OSDK application that was powered by the force of the Ontology, and I used voice agents to help the nurse initiate a new schedule. I also had an administrator who reviewed the changes and approved the changes of the Scenario and merged them into production. Once we merged those changes into production, to your live data, that triggered an outbound call. I want to take a pause here and make sure that you heard that it tried to verify that I was Peter Patient before trying to give me any information, and also that I tried to get information about Patricia Collins, but it denied me. So keep that in mind. We'll come back later, but I'm going to pass it to Kevin to explain what just happened over here.

### [08:48-10:56] Object Security Policies
[08:48] **Kevin:** Cool. Can we go back to the slides? First of all, I just want to say it was awesome that Laura could build all of that in one weekend. You might be asking yourself how she did it. Luckily, she had the entire power of the Ontology and the existing data assets already in the platform. I want to break down what she used step by step.

[09:09] First, let's talk about how this data is secured. Object Security Policies is a new feature that allows you to define granular policies on your object types within the Ontology. We want to make sure, especially with sensitive data, that the right people can only see the right things. Let's walk through how this works. Consider our Patient object. It's the object with the most sensitive data, but it's also the thing you're going to reuse across all of your workflows. Let's break down how we can permission it differently for the three users that Laura just discussed.

[09:44] First, consider the admin. Their job is to make sure that patients know when their scheduled appointments are. That doesn't mean they're providing medical care. They don't need to see that medical information. They're also not doing anything related to insurance or any other information, so they also probably don't need to see sensitive things like their social security number.

[10:05] The nurse, on the other hand, is responsible for the care and medicine of their patients. They need to know name and phone number. They also need to know internal hospital information like risk levels: should I be prioritizing this patient? Do they need someone on call all the time? Also their blood type and other things that are important to day-to-day operations.

[10:29] Lastly, let's consider the patient. A patient should not see anyone else's information, just their own. They should be able to see their very sensitive information because you've got to make sure that's right. On the flip side, take the risk level: that's an internal hospital detail. The nurses are the ones prioritizing patients, and it's not something they necessarily want to expose to all of their patients.

### [10:50-12:44] Security layers around voice agents
[10:50] **Kevin:** This was how we secured all of the objects that you saw within that OSDK app within Foundry. But inherently, we had to cross another boundary when we made that outbound call. Making a call to Laura's phone is an external system, so Laura is going to talk about how the security works there.

[11:06] **Laura:** Perfect. The last part you saw, me receiving a phone call from the hospital about Peter Patient's schedule. In order to do that, it needed to know that I was Peter Patient. It needed to know my appointment details. I want to drill down into the security layers that we've built for those inbound and outbound calls. The first one is network control. You don't want to expose your voice agent to the whole internet, so we want to make sure that you have the power to determine the network configuration of your voice agent. The next one [source text is missing here] and that there are enough guardrails on that phone call.

[11:59] The next one is model security. It's very important that some of you have geo-restriction permissions on your model, so we want to make sure we comply with those. The models that we provide you in the platform to use follow the geo-restriction guarantees that you require.

[12:14] The fourth one, as I said: it verified that I was Peter Patient before it tried to give me information about my appointment. Once it verified I was Peter Patient, it did not give me information about Patricia Collins. So we've built tools that you can use around your agent to make sure your agent performs to the standards that you want. It follows a simple pattern to build both deterministic and non-deterministic workflows. I'll pass it to Kevin to explain a bit more of the security of how we did this.

### [12:44-14:04] Workflow Lineage of the app
[12:44] **Kevin:** That was just the way we secured your data, but what about all of the other tools we use in Foundry? Laura, can you show us the Workflow Lineage?

[12:51] **Laura:** Yes, let's go to slides. Thank you.

[12:54] **Kevin:** Cool. First, I just want to highlight that that Ontology is as simple as I said earlier. We had operating rooms, we had nurses, we have surgeons, we have patients. The thing to note is that because we used Ontology-native Scenarios, we were able to do all of those sandbox changes without requiring any additional data modeling. Let's look at the Patient object as an example of one of those objects. You can see all of those properties, as we described, are here. Let's go look at the security to see those object policies in practice. You can see we've secured every row of data as well as those sensitive properties and fields that are specific to the hospital and the patient and their communications.

[13:38] Going back to the lineage, you can see that we also had a ton of functions pre-built in the platform. These are your backend tools that were already available and might be used for many workflows. Again, in Scenarios, we were able to take advantage of those existing functions because all of those changes weren't just happening on the backend. They were happening within that sandbox within the Ontology. You could call your actions, your functions, whatever tools you already had available.

### [14:04-16:13] Transactions
[14:04] **Kevin:** Let's maybe take a step back from scheduling appointments, and say I need to build even more. If Peter Patient needed to cancel their appointment, I need a cancellation workflow. There are already some functions that let me do that in this Ontology, like remove nurse assignment and remove surgeon assignment. I need to build a single atomic function that does all of those things when it gets cancelled. I'm going to talk to you about how transactions, the feature we just built, allow us to do that. Back to the slides.

[14:41] So maybe I'll set the stage a little bit. As a developer, and as there become more developers wherever you work, building different things, there are going to be different teams owning different parts of your business. Let's say one developer team owns nurse operations. One team owns doctor operations. One team owns all of the inventory. I just want to work on appointments. I don't want to have to think through all the different things that it takes to reassign a nurse, but I still want to use their existing logic.

[15:13] If I just use it without thinking too hard, I'm going to run into a problem. Let's say I run a very simple piece of logic in the front end that tries to run all of these. I unassign the nurse, I unassign the room prep, but then the call I make to unassign the doctor fails. Maybe they had a bug in their code, maybe there was even just a network blip. Now I'm in a weird state. I built an application that told the user they were canceling their appointment, but I still have a doctor assigned to an appointment that doesn't even exist.

[15:43] This is why we built transactions. As an engineer, it's incredibly important for me to know that all of these actions succeeded, or if any of them fail, they all fail. I either cancel the appointment, or I didn't. In the case that one of them fails, because they're running in a transaction, all of those changes get canceled, and none of them were ever written to the Ontology. We believe, for many of the developers here, this is a familiar, but obviously powerful, tool to develop with.

### [16:13-16:54] Summary and availability
[16:13] **Kevin:** Okay, we've talked about a lot. Let's summarize. We built some agentic workflows that were fully leveraging the power of an existing Ontology. Specifically, they use voice agents and live audio, and they were able to perform what-if analysis and operations in that persisted sandbox we call Scenarios. We provided new guardrails like Object Security Policies and transactions to make sure that those agents operated in a secure and predictable way. Some of these features are still actively in development, but we made them all available to you in some form on your DevCon stack. Please try them out during the hackathon, and reach out to the two of us if you have any questions. Thanks.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Session | Third session of the day, on Ontology foundations | 00:00 |
| Demo app build time | Built over one weekend | 00:48 |
| Cardiac bypass duration | About three hours (180 minutes) | 02:18 |
| Scenario option A | Dr. Aiko Patel, top cardiac specialist, four schedule changes | 03:36 |
| Scenario option B | Dr. Miguel Dubois, not a cardiac specialist, one minor adjustment, no nurse overtime | 03:36 |
| Outbound call appointment | ACL reconstruction with Dr. Antonio Reyes, March 4th, 2026, 3:45 p.m. Eastern Time | 06:53 |
| Confirmation ID | CONS-7B711233 | 07:51 |
| Feature | Object Security Policies: granular policies on object types | 09:09 |
| Feature | Transactions: all actions succeed or none are written to the Ontology | 15:43 |
| Voice agent security layers | Network control, model security (geo-restriction), identity verification; one layer not captured in the source | 11:06 |
| Availability | Some features still in active development; available in some form on the DevCon stack for the hackathon | 16:39 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 08:36 | Patricia Patient | Patricia Collins | medium | Patient named earlier as Patricia Collins; "Patient" likely echoes the Peter Patient persona |
| 06:45 | my day of birth | my date of birth | high | Obvious ASR or speech slip |
| 11:56 | enough railways on that phone call | enough guardrails on that phone call | medium | Context: security layers and guardrails |
| 11:39-11:56 | Source breaks after "The next one" and resumes mid-sentence | Gap marked, nothing added | medium | Chunk boundary lost the second security layer |
| 00:39 | guard rails | guardrails | high | Spelling |
| 07:51 | Voice Agent (speaker label) | Automated Phone Agent | medium | The confirmation is spoken by the same phone agent during the outbound call |
| 04:01 | Presenter | Laura | high | Same speaker; Laura plays administrator and patient in the demo |
| 08:48 | Presenter (Kevin) | Kevin | high | Label normalization |
| 12:44 | workflow lineage | Workflow Lineage | medium | Canonical product name |
| 15:13, 15:20 | Overlapping duplicated lines | Merged to one copy | high | Chunk-overlap duplicates |
