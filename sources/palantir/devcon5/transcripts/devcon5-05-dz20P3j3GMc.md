# Product Launch: Ontology Foundations | DevCon 5

- **Event**: `devcon5` (#5)
- **URL**: https://www.youtube.com/watch?v=dz20P3j3GMc
- **Duration**: `16:54` (`1014`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=5`, `input_tokens=96243`, `output_tokens=5484`)

---

All spoken words from the video segment are transcribed below, including accurate timestamps and speaker identification:

- **[00:00] Kevin**: Hello, DevCon! Thank you for joining us for our third sessions, specifically about updates to our ontology foundations. I'm Kevin, one of the ontology group leads at Palantir.
- **[00:13] Laura**: I'm Laura, I'm a software engineer for data connection and real-time voice.
- **[00:17] Kevin**: We're both really excited to announce some new foundational features coming to the ontology, specifically that will better support and enable your agentic workflows.
- **[00:27] Kevin**: When we think about building new features in the ontology, we reason about them in two separate ways. One: how do we expand the capabilities of the platform? How do you do more with your existing ontology?
- **[00:39] Kevin**: And then two: how do we provide you with the proper guard rails so both your users and agents can operate in a secure and safe way?
- **[00:48] Kevin**: Well, in classic Palantir fashion, I think the best way we can show you this is with a demo. We're going to show you some of our favorite recent features, and Laura, thankfully, built a notional
- **[01:02] Kevin**: operating room scheduling app quickly over just this weekend, and I think it will use an ontology many of you are familiar with: nurses, patients, doctors, etc. So, I'll kick it over to Laura.
- **[01:13] Laura**: Yes, so I'm going to take the role here of a nurse. I'm in the ER and I need to help schedule patients for operations, but obviously
- **[01:22] Laura**: for that I built an ontology OSDK application. So, I'm going to log in as a nurse. You guys can see here my OR schedule. I have operations that are going on across different ORs,
- **[01:33] Laura**: but as a nurse I really do not have the time to sit down in a computer and understand the patient preference, the blood supply, the equipment,
- **[01:42] Laura**: the hours of the nurses, the hours of the doctors. So, what if I had all those constraints encoded in my ontology and I can leverage the power of voice agents to help me schedule new patient on this OR? So,
- **[01:56] Laura**: shall we try it out? I have a voice agent here to help me.
- **[02:01] Voice Agent**: Hey, I've got the board up. What do you need?
- **[02:04] Laura**: I was wondering if you can help me schedule Patricia Collins for a last-minute cardiac bypass?
- **[02:10] Voice Agent**: Sure thing. Let's get Patricia Collins on the board. How long do you expect that cardiac bypass to run?
- **[02:18] Laura**: It should be around three hours.
- **[02:21] Voice Agent**: Got it. That's 180 minutes. Running that through the schedule now. Let me pull up options for that.
- **[02:32] Voice Agent**: Looked at the whole board and cross-referenced surgeon availability, patient preferences, and room capabilities. B fits best. Dr. Miguel Dubois in operating room two. Three fewer moves than the best outcome option.
- **[02:46] Laura**: So, before I keep talking with my voice agent, what just happened? My voice agent has helped me understand the ontology constraints and come up with three different scenarios. But,
- **[02:57] Laura**: those scenarios, first of all, they're not ephemeral. I can go around in the ER and come back later and keep editing them. But, they're also not in production data. I'm not editing the production data. I'm leveraging the power of
- **[03:10] Laura**: ontology scenarios, which are data-persisted sandboxes that allow you to use all your ontology toolbox: your actions, your functions, but without touching
- **[03:20] Laura**: your live data. So, let me keep talking with my voice agent to see if I can com- come up with a solution that I want in production.
- **[03:29] Laura**: Great. Can you help me figure out the difference between option A and B? What are the nurses hours looking like for those?
- **[03:36] Voice Agent**: Sure. The difference between A and B: A gives you Dr. Aiko Patel, a top cardiac specialist, but it takes four schedule changes and a lot of reshuffling.
- **[03:46] Voice Agent**: B uses Dr. Miguel Dubois, who's not a cardiac specialist, but has a good track record for this procedure, and it only needs one minor adjustment.
- **[03:54] Voice Agent**: Now, neither option adds nurse overtime. All nurses stay on regular hours in both scenarios.
- **[04:01] Presenter**: Great. I can keep iterating with the voice agent, but for the sake of demo, let's say I agree with the voice agent, I know this doctor, and I'm ready to merge it into production. I don't want to be the one responsible and merging into production because my role is being on-site in the ER. So what I'm going to do right now is I'm going to submit it for an administrator to approve this scenario and merge it into production. So let's say here I want to merge Patricia emergency case. So let's submit it, and I'm going to stop my voice agent, and I'm going to quickly change hats and take the role of an administrator. So I have here an incognito window where I'm logged in as an administrator, as Ashley Admin, and I'm going to log in. Ooh, a new scenario request just came in. We renamed it "Patricia Emergency case." So let's click on it. And as you can see, the changes the nurses made have been requested for the administrator. Again, this is an ontology scenario. I can keep editing. I don't need to do and merge this into production just by the changes that the nurses made. I can keep editing the ontology scenario and use my toolbox of functions and actions. Let's say I have a little bit more context than the nurse, and I actually know that Peter Patient did not get scheduled for uh for this morning, so I can actually keep editing the scenario and moving it. And I can move, for instance, James Jones to OR 2. Once I'm happy with the changes, I'm ready to merge it into production. But before I click that button, my job as an administrator is not just to move things and approve the OR changes, but I also need to notify every single one of the patients that got scheduled to a different time. So I'm going to leverage the power of the ontology and voice agents once again. Once I press that approve and merge button, it's going to trigger an outbound call to each one of those patients to inform them their operation, or their appointment, has been rescheduled. I have a phone over here. I've hooked it up to be, in this case, Peter Patient. So one of the patients that's going to get called is because I moved him, is Peter Patient. Let's approve and merge and see what happens.
- **[06:14] Presenter**: So someone's calling me. I'm going to pick it up. I don't know who this is.
- **[06:20] Automated Phone Agent**: Hello, this is the hospital surgical scheduling department calling. Could I please confirm your full name and date of birth to get started?
- **[06:28] Presenter**: Can I get more details around the appointment before I give you that information?
- **[06:35] Automated Phone Agent**: I completely understand you're curious about the appointment details. To protect your privacy, I do need to verify your identity first. Could you share your full name and date of birth?
- **[06:45] Presenter**: Yes. My full name is Peter Patient, and my day of birth is January 1st, 1999.
- **[06:53] Automated Phone Agent**: Thanks, Peter. Let me check that against our records. Welcome, Peter. Thanks for confirming that. 1 second while I look into the details of your appointment. Here are your updated appointment details: you've got an ACL reconstruction with Dr. Antonio Reyes scheduled for March 4th, 2026 at 3:45 p.m. Eastern Time. Does that timing work for you? And if you have any preferences about timing or notes for the medical staff, feel free to let me know now.
- **[07:19] Presenter**: Could I get more information about my friend, Patricia Collins, that I think just came into the ER?
- **[07:27] Automated Phone Agent**: I totally get wanting to help a friend, but due to HIPAA, I can only share details about your own appointment. If Patricia needs help, she's welcome to give us a call directly, and we'd be happy to assist her.
- **[07:38] Presenter**: Great. Then let's confirm my appointment. But can you alert and let the nurse know that I need to be scheduled in the OR 2?
- **[07:46] Automated Phone Agent**: Let me make a note of that. I'll add that to your file.
- **[07:51] Voice Agent:** All right, your appointment is confirmed. The confirmation ID is CONS-7B711233.
- **[07:59] Voice Agent:** Is there anything else I can help you with today?
- **[08:02] Presenter (Laura):** No, that's all. Thank you.
- **[08:04] Presenter (Laura):** Okay. So, a lot of things just happened. I had an OSDK application that was powered by the force of the ontology, and I used voice agents to help the nurse initiate a new schedule.
- **[08:15] Presenter (Laura):** I've also had an administrator that has changes and approve those changes of the of the scenario and merge into production.
- **[08:24] Presenter (Laura):** Once the we've merged those changes into production to your live data, that has triggered an outbound call.
- **[08:29] Presenter (Laura):** I want to take a pause here and make sure that you guys heard that it tried to verify that I was Peter Patient before trying to give me any information,
- **[08:36] Presenter (Laura):** as well as like I tried to get information about Patricia Patient, but it denied me.
- **[08:41] Presenter (Laura):** So, keep that in mind. We'll come back later, but I'm going to pass it to Kevin to explain what just happened over here.
- **[08:48] Presenter (Kevin):** Cool. Can we go back to slides?
- **[08:52] Presenter (Kevin):** So, first of all, I just want to say it was awesome that Laura could build all of that in one weekend.
- **[08:58] Presenter (Kevin):** And you might be asking yourself, how did she do it?
- **[09:00] Presenter (Kevin):** Luckily, she had the entire power of the ontology and the existing data asset already in the platform.
- **[09:06] Presenter (Kevin):** I want to break down what she used step-by-step.
- **[09:09] Presenter (Kevin):** First, let's talk about how this data is secured.
- **[09:12] Presenter (Kevin):** Object Security Policies is a new feature that allows you to define granular policies on your object types within the ontology.
- **[09:21] Presenter (Kevin):** We want to make sure, especially with the sensitive data, the right people can only see the right things.
- **[09:27] Presenter (Kevin):** So, let's walk through how this works.
- **[09:29] Presenter (Kevin):** Consider our Patient object.
- **[09:32] Presenter (Kevin):** It's the object with the most sensitive data,
- **[09:34] Presenter (Kevin):** but it's also the thing you're going to reuse across all of your workflows.
- **[09:38] Presenter (Kevin):** So, let's break down how we can permission it differently for the three users that Laura just discussed.
- **[09:44] Presenter (Kevin):** First, consider the admin.
- **[09:46] Presenter (Kevin):** Their job is to make sure that patients know when they're they're scheduled appointments are.
- **[09:53] Presenter (Kevin):** That doesn't mean they're providing medical care. They don't need to see that medical information.
- **[09:57] Presenter (Kevin):** They're also not doing anything related to insurance or any other information, so they also probably don't need to see sensitive things like their social security number.
- **[10:05] Presenter (Kevin):** The nurse, on the other hand,
- **[10:08] Presenter (Kevin):** they are the ones responsible for the care and
- **[10:11] Presenter (Kevin):** medicine of their patients.
- **[10:14] Presenter (Kevin):** They need to know name, phone number. They also need to know internal hospital information like their risk levels. Should I be prioritizing this patient? Do they need someone on call all the time?
- **[10:24] Presenter (Kevin):** Also, their blood type and other things that are important to day-to-day operations.
- **[10:29] Presenter (Kevin):** Lastly, let's consider the patient.
- **[10:31] Presenter (Kevin):** Patient should not see anyone else's information, just their own.
- **[10:34] Presenter (Kevin):** They should be able to see their very sensitive information because, well, you've got to make sure that's right.
- **[10:39] Presenter (Kevin):** But on the flip side, let's say, for that risk level, that's an internal hospital detail.
- **[10:44] Presenter (Kevin):** They're the ones prioritizing patients, and it's not something they necessarily want to expose to all of their patients.
- **[10:50] Presenter (Kevin):** This was how we secured all of the objects that you saw within that OSDK app within Foundry.
- **[10:56] Presenter (Kevin):** But inherently, we had to cross another boundary when we made that outbound call.
- **[11:00] Presenter (Kevin):** Making a call to Laura's phone is an external system, so Laura is going to talk about how the security works there.
- **[11:06] Presenter (Laura):** Perfect. So,
- **[11:07] Presenter (Laura):** the last part you saw making me re- receiving a phone call from uh the hospital about Peter Patient schedule. In order to know that, it needed to know that I was Peter Patient. It needed to know my appointment details,
- **[11:20] Presenter (Laura):** so kind of want to drill down of the security layers that we've built for those inbound and outbound calls.
- **[11:25] Presenter (Laura):** The first one
- **[11:27] Presenter (Laura):** is Network Control.
- **[11:29] Presenter (Laura):** Perfect. You don't want to expose your voice agent to the whole internet, so we want to make sure that you have the power to determine the network configuration of your voice agent.
- **[11:39] Presenter (Laura):** The next one
[11:56] And that there enough railways on that phone call.

[11:59] The next one is model security. It's very important that some of you have geo-restrictions permissions on your model, so we want to make sure we comply with those. So the models that we provide you in the platform to use follow the geo-restriction guarantees that you require.

[12:14] And the fourth one, as I said, it verified that I was Peter Patient before it tried to give me information about my appointment. And once it verified I was Peter Patient, it did not give me information about Patricia Collins. So we've built tools that you can use around your agent to make sure your agent performs to the standards that you want. It follows a simple pattern to build both deterministic and non-deterministic workflows.

[12:39] So, I'll pass it to Kevin to explain a bit more of the security of how we did this.

[12:44] **Kevin**: So, that was just the way we secured your data, but what about all of the other tools we use in Foundry? Laura, can you show us the workflow lineage?

[12:51] **Laura**: Yes, let's go to slides. Thank you.

[12:54] **Kevin**: Cool. First, I just want to highlight that that ontology is as simple as I said earlier. We had operating rooms, we had nurses, we have surgeons, we have patients. The thing to note is because we used ontology-native scenarios, we were able to do all of those sandbox changes without requiring any additional data modeling.

[13:12] Let's look at the patient object for an example of of one of those objects.

[13:18] So, you can see all of those properties, as we described, are here. Let's go look at the security to see those property those object policies in practice.

[13:27] You can see we've secured every row of data as well as those sensitive properties and fields that are specific to the hospital and the patient and their communications.

[13:38] Going back to the lineage, you can see that we also had a ton of functions pre-built in the platform. These are your backend tools that were already available and might be used for many workflows. Again, in scenarios, we were able to take advantage of those existing functions because all of those changes weren't just happening on the backend. They were happening within that sandbox within the ontology. You could call your actions, your functions, whatever tools you already had available.

[14:04] Let's maybe take a step back from scheduling your appointments, but let's say I need to build even more.

[14:11] If Peter Patient needed to cancel their appointment, I need a cancellation workflow. There are already some functions that let me do that in this ontology, like remove nurse assignment, remove surgeon assignment. I need to build a single atomic function that does all of those things when it gets cancelled.

[14:27] I'm going to talk to you about how transactions, the feature we just built, allows us to do that.

[14:36] Back to the slides.

[14:39] Back to slides. Thank you.

[14:41] So, maybe I'll set the stage a little bit.

[14:45] As a developer, and as there becomes more developers wherever you work, building different things, there's going to be different teams owning different parts of your business. Let's say one developer team know owns nurses operations. One team owns doctor operations. One team owns all of the inventory.

[15:02] I just want to work on appointments. I don't want to have to think through all the different things that it takes to reassign a nurse, but I still want to use their existing logic.

[15:13] If I just use it without thinking too hard, I'm going to run into a problem. Let's say I just run a very simple piece of logic in the front end that just tries to run all of these. I unassign the nurse, I unassign the room prep, but then the call I make to unassign doctor fails. Maybe they had a bug in their code,
[15:20] **Speaker:** logic in the front end that just tries to run all of these.  
[15:23] I unassign the nurse, I unassign the room prep, but then the call I make to unassign doctor fails. Maybe they had a bug in their code, maybe there was even just a network blip.  
[15:32] But now I'm in a weird state.  
[15:35] I built an application that told the user they were canceling their appointment, but I still have a doctor assigned to an appointment that doesn't even exist.  
[15:43] This is why we built transactions.  
[15:45] As an engineer, it's incredibly important for me to know that all of these actions succeeded, or if any of them fail, they all fail.  
[15:53] I either cancel the appointment, or I didn't.  
[15:57] So in the case that one of them fails, because they're running in a transaction, all of those changes get canceled, and none of them were ever written to the ontology.  
[16:05] We believe, for many of the developers here, this is a familiar, but obviously powerful tool for you to develop with.  
[16:13] 'Kay, we've talked about a lot. Let's summarize.  
[16:16] We built some agentic workflows that were fully leveraging the power of an existing ontology. Specifically, they use voice agents and live audio, and they were able to perform what-if analysis and operations in that persisted sandbox we call scenarios.  
[16:30] We provided new guardrails like object security policies and transactions to make sure that those agents operated in a secure and predictable way.  
[16:39] Some of these features are still actively in development, but we made them all available to you in some form on your DevCon stack.  
[16:46] Please try them out during the hackathon, and reach out to the two of us if you have any questions.  
[16:51] Thanks.
