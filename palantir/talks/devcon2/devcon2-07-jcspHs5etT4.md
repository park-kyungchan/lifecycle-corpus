---
event: devcon2
index: 7
video_id: jcspHs5etT4
title: "ElevenLabs: Ontology-Driven Voice Agents | DevCon 2"
url: https://www.youtube.com/watch?v=jcspHs5etT4
duration: 29:13
session_type: code-in-prod
speakers:
  - name: Alex Holt
    role: engineer on the engineering team at ElevenLabs
  - name: Helen Qi
    role: TPM at Palantir
  - name: Jake Richards
    role: developer at Palantir
  - name: Eric
    role: ElevenLabs demo voice agent (played clip)
  - name: Alexis
    role: ElevenLabs support voice agent on the ElevenLabs website (played clip)
  - name: Unknown speaker 1
    role: hospital voice agent in the live prior authorization call
  - name: Unknown speaker 2
    role: AI-generated epic movie trailer voice in the text-to-speech demo
products: [Palantir, Foundry, Ontology, AIP, AIP Logic, Workshop, Workflow Builder, OSDK, Automate]
organizations: [ElevenLabs, Twilio, Palantir]
summary: ElevenLabs engineer Alex Holt introduces ElevenLabs text-to-speech models and its Conversational AI agent product, showing a generic agent that fails without context and a production support agent with a knowledge base. Palantir's Helen Qi describes the architecture in which the Foundry Ontology supplies context to an ElevenLabs agent, Foundry automations trigger calls through a Twilio webhook, and call results are written back to the Ontology. Jake Richards demos a hospital operations workflow where an AI voice agent phones an insurance provider for prior authorization, with the transcript, extracted authorization number and evals written back to the Ontology. He then explains the build with actions, TypeScript functions, webhooks, Twilio conference calls, the Ontology SDK, Workflow Builder and Automate. Alex closes with other use cases and free ElevenLabs credits for attendees.
keywords: [voice agents, ontology, elevenlabs, conversational ai, twilio, prior authorization, hospital operations, text-to-speech, webhooks, evals, write-back, knowledge base, conference calls, automate]
source: palantir/raw/talks/devcon2/devcon2-07-jcspHs5etT4.md
corrections: 17
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# ElevenLabs: Ontology-Driven Voice Agents | DevCon 2

## TL;DR
- ElevenLabs was founded in 2022, has a voice library of over 5,000 voices, and says it has users at over 50% of Fortune 500 companies.
- ElevenLabs Conversational AI stitches an LLM, voice models, and models for turn-taking and interruption detection into a voice agent; a knowledge base gives the agent product context (the production agent "Alexis" answers hundreds of user queries every day).
- Architecture: the Foundry Ontology sends context to the ElevenLabs agent, Foundry automations trigger calls via a webhook to Twilio, and the call context is sent back to the Ontology for record-keeping and evals.
- Live demo: a voice agent called a simulated insurance provider for prior authorization of Anna Grant's cholesterol test and obtained authorization number 1237890 for March 2nd through March 5th.
- After the call the transcript is used to extract the authorization number and date range, run evals, and write failures back to the Ontology; the procedure then moved to the ready column.
- The implementation uses an action backed by a TypeScript function, an automated call object, webhooks to the Twilio and ElevenLabs REST APIs, Twilio conference calls, the Ontology SDK and Automate, in a few hundred lines of code.
- Attendees get a free ElevenLabs subscription for three months with around $70 of credits and a starter template.

## Outline
1. [00:08-01:24] Welcome, introductions and agenda
2. [01:24-05:39] ElevenLabs and its text-to-speech models
   2.1 [01:24-02:28] About ElevenLabs
   2.2 [02:28-05:39] Text-to-speech demo and the voice library
3. [05:39-14:59] Voice agents and ElevenLabs Conversational AI
   3.1 [05:39-07:32] From text-to-speech to voice agents and Conversational AI
   3.2 [07:32-10:09] Demo: a voice agent without context
   3.3 [10:09-11:23] What the demo showed
   3.4 [11:23-14:59] Knowledge base, a production support agent, and Foundry as context
4. [14:59-17:51] Foundry as the backbone for voice agents: use cases and architecture
5. [17:51-25:36] Demo: hospital operations
   5.1 [17:51-21:09] The prior authorization call
   5.2 [21:09-23:02] Extracting results, evals and writing failures back to the Ontology
   5.3 [23:02-25:36] Under the hood: actions, webhooks, Twilio conference calls and Workflow Builder
6. [25:36-29:13] Hand-back, other use cases and closing

## Transcript

### [00:08-01:24] Welcome, introductions and agenda

[00:08] **Alex Holt:** Okay. So, hi everyone. Welcome to our code in production talk, where we're going to be discussing how to build automated phone calls, or automate phone calls, using Palantir Foundry's Ontology and ElevenLabs voice models.

[00:46] **Alex Holt:** So, to introduce myself, I'm Alex. I'm from the engineering team at ElevenLabs. And with me on stage,

[00:46] **Helen Qi:** I'm Helen. I'm a TPM at Palantir.

[00:46] **Jake Richards:** And I'm Jake. I'm a dev at Palantir.

[00:46] **Alex Holt:** So throughout this talk, we're going to do kind of three main things. So, I'm going to give you first an introduction to who ElevenLabs are and why I'm here. We're then going to, I'm going to give a quick introduction to voice agents and the advent of voice and AI and what that can achieve. And then we're going to talk about, and we're going to show you, how Ontology can power deeply powerful and intelligent agents that can interact with users to solve problems through voice and through conversation.


### [01:24-02:28] About ElevenLabs

[01:24] **Alex Holt:** So to give you a quick introduction to ElevenLabs for those that haven't heard of us. ElevenLabs is an AI research company and an audio products company. So we build foundational generative AI models in the audio space, with a mission of making content accessible across multiple languages through voice. So, we're a relatively young company like most generative AI companies are. We were founded in 2022.

[02:02] **Alex Holt:** But we've seen great success on the back of our first models and are now used by tens of millions of users, and have users at over 50% of all Fortune 500 companies who are using our models to generate voice and other audio artifacts. So, what I'm going to do is I'm actually going to show you what we do and not just talk about it. So, I'm going to quickly jump into a demo of our platform.


### [02:28-05:39] Text-to-speech demo and the voice library

[02:28] **Alex Holt:** And this is a very ambitious demo from an AV setup perspective. So hopefully everything is working. So what you can see on the screen is the ElevenLabs platform. And it's our first basic building block for working with AI in the audio world. And so this is our text-to-speech interface. So, what I can do here is I'm going to show you one of our foundational models that we've built for converting text into voice. And hopefully you'll agree it sounds pretty humanlike. And if you compare it to the answer machine robots, the pre-AI ones, you'll notice a significant difference. So, I'm going to go ahead and enter some text. This is DevCon, so an epic movie trailer voice feels appropriate. This is one of the voices that we have on our platform that we've generated by working with voice artists. And we're going to generate audio.

[03:07] **Unknown speaker 2:** Hi everyone. It's so great to be here at DevCon. Well, I'm not really here. I'm AI, so I'm not really anywhere. My voice has been generated using one of ElevenLabs' cutting-edge AI models. Notice how epic my voice sounds. I can pause well. I can also speak Spanish.

[03:45] **Alex Holt:** So hopefully you'll agree that sounds pretty good. And there are a few things that go into that. So firstly, our model is able to detect the context of what is being said, as opposed to just having a set of rules for how to say particular words or vowels. So what that means is it can insert pauses where they're appropriate. It can insert breaths where it needs to, and it can pronounce words based on the context. So it can say read or read. It's also able to speak multiple languages, and apply the correct intonation and pronunciation for those languages as well. The other thing that's really cool about this, as I mentioned, I chose an epic movie trailer voice for this, but actually we have a voice library of over 5,000 different voices available. And those span across different genders, ages, languages, regional dialects, styles. And so what that means is that when you're creating content for your enterprise or your organization, you can choose a voice that really represents what your intent is. So if you're looking at support use cases, your support voice could sound like somebody that's giving you support from down the road, your region, and exactly what you'd expect. If you're looking at promotional content, you can have a voice that sounds very Hollywood and very polished and very epic movie trailer. And if you're looking at sales, you can have a voice that potentially appeals to the target customers that you're actually looking to sell to.


### [05:39-07:32] From text-to-speech to voice agents and Conversational AI

[05:39] **Alex Holt:** Now, the topic of this talk is about voice agents. So having shown that first building block, these foundational models for doing text to speech, I'm sure you're wondering, okay, how do we take that and what might we want to build with that? And so voice agents are a conclusion that most people will come to, and the idea is, okay, what happens if we take an LLM that I can chat to with a keyboard and apply a voice model to that, so I now can converse with my AI agent. And actually when the company was first starting, we found that lots of people came to this conclusion. We're trying to build exactly this. But it's very hard for a whole bunch of reasons which I'll get into in a second. And so one of the things that we've recently launched is our Conversational AI product, which makes it very, very easy to take an off-the-shelf LLM, our voices and our other AI audio models and combine those to very rapidly create agents. So what I'm going to do now is I'm going to show you what that looks like. And what we're going to do is create an agent that I can talk to that's going to help me build something later on at DevCon. So, it's basically as simple as coming into our tool, choosing how it's going to greet me and providing an opening sentence and opening remark, giving it an LLM system prompt. If I want to, I can pick any of the LLM providers or a fine-tuned LLM that I have available myself and then select the all-important voice. And what the ElevenLabs platform does is it stitches together the LLM of choice, our voice models, models for detecting what a user is saying, models for detecting when a user is saying something versus when they're finished speaking, models for detecting interruptions, and flow handling. And we're able to basically, with a single click, create a voice agent I can talk to.


### [07:32-10:09] Demo: a voice agent without context

[07:32] **Eric:** Hi, I'm Eric. It's great to be at DevCon. What are you planning to build?

[07:32] **Alex Holt:** Hey, Eric. I'm looking to build a voice agent that can teach me how to build voice agents.

[07:32] **Eric:** Hello. That's an awesome project. I'm excited.

[07:32] **Alex Holt:** Yes, I can hear you now. So, I think what's happening here is that the AV is picking up an echo of what I'm saying, what the laptop is saying as it's saying it. So, I'm going to switch over to a video. This is real. But you can play with it later on. But the AV for this is perhaps suffering a little bit.

[08:07] **Eric:** I understand. It sounds like you're having some audio issues with the fantastic. That's a great

[08:07] **Eric:** Hi, I'm Eric. It's great to be at DevCon. What are you planning to build?

[08:46] **Alex Holt:** Hi, Eric. I'm planning to build a voice

[08:46] **Eric:** That's awesome. I'm a big fan of voice agents. What kind of voice agent are you building? What's the purpose of it?

[08:46] **Alex Holt:** I'm thinking something for support.

[08:46] **Eric:** That's a great idea. Support agents can really help customers. What kind of support are you thinking of? Is it for a specific product or service?

[08:46] **Alex Holt:** I'm just going to, I think I'm more interested in how to build it. I'm a developer after all.

[09:14] **Eric:** Of course. It's always good to get a solid understanding of the technology before diving into a project. What are you most curious about? Are you thinking about using a specific platform or programming language?

[09:14] **Alex Holt:** Yeah, I want to use ElevenLabs Conversational AI.

[09:14] **Eric:** That's a great choice. ElevenLabs is a powerful platform for building conversation.

[09:14] **Alex Holt:** Can you tell me what are the languages that you have SDKs for for the ElevenLabs Conversational AI product?

[09:42] **Eric:** You're right. I got carried away. I'm still learning about all the different tools out there. I'm not familiar with the ElevenLabs Conversational AI product or its SDKs. I'm still under development, so I don't have access to that kind of information yet. However, I can help you find the information you need. Do you know where I can find the ElevenLabs documentation? Maybe we can look at their website together.

[09:42] **Alex Holt:** That's not very useful. Thanks though.

[10:09] **Eric:** I understand your frustration. I'm still learning and I'm not able to help you with that specific question. I'm working on getting better at finding


### [10:09-11:23] What the demo showed

[10:09] **Alex Holt:** Okay, so what we just saw was a call with the agent. It's actually using exactly the same config. I recorded it just before this talk. And hopefully you'll notice a few things. So firstly, the conversation flow works pretty well. So the agent, because we've built these models from scratch to really have low latency, and we've then spent a lot of time orchestrating the plumbing between all of these audio models plus the LLM, can respond very, very quickly to what I'm saying. You may have also noticed there were a few times where I tried to trick the agent by interrupting it and taking pauses in the middle of my sentences. And actually the agent is able to react as a human would to those things. So, it's able to detect when I take a pause versus finish and ask a question. It's able to stop talking when I interrupt it, and then pick up the conversation without hallucinating that it said the full LLM response and things like this. The other thing you probably noticed is that it wasn't very useful. It wasn't actually able to answer my question. And so one of the things that is no surprise to anybody in this room is that one of the most important things when working with LLMs is you need to be able to give it context on your enterprise, on your product, on your business so that it can actually be useful and answer queries.


### [11:23-14:59] Knowledge base, a production support agent, and Foundry as context

[11:23] **Alex Holt:** And so let's try and go back to the agent and I'm going to show you one of the solutions that we have for this. So by coming into this config a little bit further down, we have the concept of a knowledge base. So here what we can do is we can actually go and start to feed that agent information about my enterprise, my business, my products, by uploading files or by pointing it to public documentation that it can scrape that information from. So here I'm adding a document from our public docs page. And in fact, to skip to the end product, we've actually done this already. And so this is our in-production user documentation for our platform, our website. And you'll see in the bottom right-hand corner, we have a widget, which is our conversation IO [?] widget. And so let's go and try having the same conversation I had with my naive three-sentence off-the-shelf LLM, but now with who we call Alexis, who is currently on our website in production answering hundreds of user queries every day.

[12:39] **Alexis:** Hi, this is Alexis from ElevenLabs support. How can I help you today?

[12:39] **Alex Holt:** Hey Alexis, I want to create a voice agent using Conversational AI. Can you tell me how I do that?

[12:39] **Alexis:** To create a voice agent using ElevenLabs' Conversational AI, you can start by exploring our documentation on deploying customized voice agents. This will guide you through setting up your agent, integrating it with various platform.

[12:39] **Alex Holt:** A specific question, do you have a Python

[12:39] **Alexis:** Yes, ElevenLabs offers a Python SDK for deploying customized interactive voice agents. This SDK will help you build your voice agent efficiently.

[13:16] **Alex Holt:** That sounds great. Would you like to show me how to use it? Can you show me the docs?

[13:16] **Alexis:** I've directed you to the documentation for the Python SDK. There you'll find detailed instructions on how to use it for creating voice agents. If you have any more questions, feel free to ask.

[13:16] **Alex Holt:** Yeah, that's everything. Thanks so much.

[13:43] **Alex Holt:** Okay. So what you can see here is not only does it have an understanding of our products and what SDKs are available because it's got that knowledge base, it's also able to interact with the user's browser and the client. And some of the things I didn't show you is it's also able to interact with external systems to make API calls during the conversation to fetch real-time information, real-time data. So moving back to the slides, what I showed very quickly was a couple of things. So firstly, I showed you that our AI models for generating voice, how great they sound and how strong a variety of voices are, so that you can use those for whatever content you're trying to create. Secondly, I showed you it's now really, really easy to create AI agents that you can speak to instead of typing and chatting with via keyboard. And thirdly, I showed you that those agents are only really useful if they have a context of your product, your enterprise, your use case. I showed you one way of doing that, but of course there's another way of doing that which is incredibly powerful, which is, what happens if you take your existing Palantir Foundry Ontology, which understands your enterprise holistically, and then combine that with our voice technology in order to create deeply powerful AI agents. And so to talk about how that integration works, I'm going to hand over to Helen.


### [14:59-17:51] Foundry as the backbone for voice agents: use cases and architecture

[14:59] **Helen Qi:** Awesome. Thanks, Alex. Cool. So, as you guys saw from Alex's demo, voice agents are incredibly powerful, but without the right context, they can fall short in your workflows. And this is where Foundry comes in, able to turn your voice agents into powerful, intelligent assistants by using data-driven insights from the Ontology.

[15:26] **Helen Qi:** So imagine there are a few industries that already could benefit from these voice agents. You have insurance companies that have mandatory compliance laws where they have to answer their phone calls. You also have workflows in the healthcare industry, like patient scheduling workflows, and even just general customer service workflows. So, traditional non-voice solutions today often fall short and lead to suboptimal user experiences. And while voice agents by themselves can't solve these problems, by having Foundry as the backbone to these voice agents, we can inject the right context from the different industries and domain knowledge. Also provide historical context and also even give feedback so that the voice agent can continuously learn and become more tailored to your specific use case. So because Foundry already houses your operational workflows in its platform, it's a lot easier to extend and add voice agents and voice tech on top of your use cases. So diving a bit deeper into the architecture, we start off with Foundry, which has the context in the Ontology, and this is sent over to the ElevenLabs agent so that it's well informed for when it actually has to talk to your users.

[16:35] **Helen Qi:** Foundry also houses your operational workflows and permissions so that all actions taken in your platform are secure. The automations in Foundry are what can actually trigger the phone calls without needing a human in the loop at every step of the way. And this calls out to Twilio, which handles the phone call orchestration, which is called from Foundry through a webhook out to Twilio. During the actual phone call, we add the ElevenLabs agent to the call. And again, because it has the Ontology context, it's able to answer the users in a useful way. After the phone call finishes, then we can send back the phone call context to Foundry into the Ontology for historical record-keeping. And also you can use the AIP toolkit and things such as eval to make sure that the voice agent can basically improve over time and become more tailored to your use case. So without further ado, I'll hand it over to Jake to show this implementation in action.


[17:15] **Jake Richards:** Awesome. Thanks, Helen. Let me switch to, oh, see, you've got to go to the screen. Let me, sorry, this page. Okay.

### [17:51-21:09] Demo: hospital operations and the prior authorization call

[17:51] **Jake Richards:** Yeah. So now I'm going to walk you through a potential use case we're building at Palantir here for hospital operations. So every day we see that hospitals lose countless hours to administrative tasks that should be automated. So, imagine I work at a hospital and it's my responsibility to make sure that everything is in order for our upcoming procedures. On the left-hand side of my dashboard, you'll see a list of procedures that need my attention. So, if we take a look at Anna Grant's upcoming cholesterol test, and I'll try to zoom in, you'll see that her prior authorization status is still pending. And since this is time-sensitive, I'd usually have to call the insurance provider myself and sit on hold for what feels like forever just to get a simple approval.

[18:28] **Jake Richards:** So, what if I could have an AI voice agent call for me? Well, for me as a human to make this call, I would need the details about the patient and the procedure so that I can answer any questions that come up on the call that the insurance provider might ask me. And the same goes for an AI agent. So, because all these details are already available in my Ontology, I can easily inject these as context into my agent before putting them on the phone. So you can see how I can plug the context into a first message and a system prompt, where I task the agent to return me an authorization number and the approved date range. So let's give it a try. Another ambitious live demo. So in practice you could trigger these offic [?] button, the AI agent will call on behalf of the hospital and I will play the role of the insurance provider. Let's try the call. See, my phone is ringing, for proof. This is live. Sorry.

[19:35] **Unknown speaker 1:** Hello. I'm calling to obtain prior authorization for patient Anna Grant with member number 5678, code 82465. Could you please provide me an authorization status and a range of authorized dates for the

[19:35] **Jake Richards:** I'm going to make him repeat that. Sorry, I didn't hear you. Can you please repeat?

[19:35] **Unknown speaker 1:** Hello. I am calling to obtain prior authorization for patient Anna Grant with member number 5678 for CPT code 82465. Could you please provide me with an authorization status and a range of authorized dates for the patient's procedure?

[19:35] **Jake Richards:** Sure, but can you first confirm the procedure name and the scheduled date?

[20:13] **Unknown speaker 1:** The procedure is a cholesterol test and the scheduled date is March 2, 2025.

[20:13] **Jake Richards:** Got it. Okay, cool. And can you also confirm why this procedure is medically

[20:13] **Unknown speaker 1:** Anna Grant requires prior authorization for a cholesterol test due to her physician's concern about her elevated cholesterol levels, which could increase her risk for cardiovascular diseases.

[20:39] **Jake Richards:** Got it. Okay, it looks like I can authorize this procedure. And the authorization number is 1237890 and the approved date range is March 2nd through March 5th.

[20:39] **Unknown speaker 1:** Thank you.

[20:39] **Jake Richards:** Are you going to hang up now?

[20:39] **Unknown speaker 1:** Yes. Thank you for your time.

[20:39] **Jake Richards:** Let's go. It worked. Yeah.


### [21:09-23:02] Extracting results, evals and writing failures back to the Ontology

[21:09] **Jake Richards:** So throughout the call, you can see that the agent had the right amount of information to effectively answer my questions, and it did obtain the authorization number. So at this time, we're waiting for ElevenLabs to process and return us a transcript, which hopefully comes here in a few seconds. Usually only takes a second. Maybe. Yes. Okay. So now you can see that the procedure has moved over to the ready column in my dashboard on the right-hand side over here. And we can see that we were able to extract the authorization number, as I told it, 1, 2, 3, and then the approved date ranges here as well. And so this is actually extracted from the raw text transcript that we get back from ElevenLabs as soon as the call completes.

[21:47] **Jake Richards:** In addition to these details that we're extracting, we're also running some evals on the transcript to determine whether the user was happy and whether the agent was able to answer all the user's questions on the call. We can use these evals to continually improve our agent's performance over time and so that we can make sure we're providing the right details and make sure we're refining appropriately. And so in the case where the agent isn't able to obtain prior authorization, we can have the agent provide a summary of the next steps that a human would need to take in order to get this done. So my zoom is a little weird, but in this case, it looks like the patient's information was not found in the system. And in this case, it looks like they want us to send a full authorization packet to their office email address. And so the other important thing here is that for these failures, we're also writing these back into our Ontology. That way, we can continually identify the most common issues that come up to make sure we're not missing important details that the agent will need while on the phone. So, I've shown you our hospital operations. You've seen how effective the voice agent can be on the call. And I've also shown you how we can close the loop in both the success and failure cases by writing back into our Ontology. So let's take a look now under the hood at how we built this.


### [23:02-25:36] Under the hood: actions, webhooks, Twilio conference calls and Workflow Builder

[23:02] **Jake Richards:** So when I click this call button in Foundry, it actually triggers an action which is backed by a TypeScript function. And in here you'll see that I have this automated call object that I use to track the state of the ongoing call, especially as the events are happening on the Twilio side with the call state changing. And in here you can see I also have a couple of webhooks that allow me to make outbound calls to the Twilio REST API to do this call orchestration, and also the ElevenLabs REST API to inject our first message and system prompt as context into our agent. We also need to hit the REST API at the end once the call is over to fetch the conversation details, any pop [?] to my ElevenLabs dashboard.

[23:42] **Jake Richards:** Hopefully you can see this. You'll see that my agent is connected directly to a Twilio phone number. This is like a two-step process. Super easy to set up, and it also unlocks all the inbound call use cases. So like if you wanted to have an AI customer support agent on the phone, they just call this number and it works. For our case, we have a little bit of a more complex setup because we need to make an outbound call to the insurance provider. And so at a high level, the way we tackled this was with Twilio conference calls. And so the way that we're doing this is we can make an outbound call to both the AI agent and the insurance provider at the same time and then put them on the same line. And the thing that's beautiful about this is that Twilio can manage the state of the call for us. ElevenLabs can manage the website [?] connection and the audio stream for the voice model. And then all we have to do in Foundry is provide the context and tools ahead of time that the agent will need on the call, and then write the details from the transcript and also store the raw transcript in our Ontology after the fact.

[24:21] **Jake Richards:** So to round it out, let's take a look at the architecture as visualized in my Workflow Builder graph. Hopefully you can see this as well. You can see how my Workshop module is connected to my actions and my objects in my Ontology. And so when I click that button, it triggers this action, create conference call. We write through to our external systems to update the agent configuration and make sure we're dialing the Twilio phone number correctly. You can also see that this automated call is the source of truth for everything that's happening. And so when something happens on the Twilio side, like if the user answers the phone, that will actually funnel through to our Ontology SDK that we've set up, because the Ontology SDK allows us to expose a set of endpoints that we can call through to actions to handle the conference status changes to make sure that our automated call objects are in sync. The transcript is also written back to this automated call object so that we can trigger any downstream workflows that we might want to with Automate. So in this case I have maybe another action. This might be to notify the patient the procedure was confirmed, or perhaps I want to do some more processing on that transcript in AIP Logic, where I have all the context for my Ontology.


### [25:36-29:13] Hand-back, other use cases and closing

[25:36] **Jake Richards:** So yeah, so with this you can see how, with just a few hundred lines of code and the power of Foundry's Ontology, we can deploy an AI agent to streamline hospital operations. These agents are unlocking all new kinds of workflows and all new levels of efficiency. So, I'm super excited about it and I will hand it back to Alex to talk through how we can bring this technology to other industries.


[25:36] **Alex Holt:** And so, if we'd like to go back to the slides just to finish on. So, what we've seen today is we've seen voice agents being used in hospital operations to simplify that information exchange between insurance providers and healthcare providers. I also showed you a demonstration of how it can be used in a customer support use case, for users to self-serve getting information about products. We're seeing loads of applications for voice agents in almost every field. And so to give some further examples, learning and development. So imagine every year, instead of doing your cyber security refresher training as a slideshow that you walk through and then the five multiple choice questions at the end, there is actually somebody that interacts with you and talks to you about some of the interesting topics and can help you learn in a better way, or personalized tutors for studies. We're seeing it in promotional, advertising and marketing use cases. So imagine instead of watching a trailer for your film, you could actually go to the website and speak to the main protagonist. And someone's generated that by just cloning the main protagonist's voice and uploading the script, or part of the script, as a knowledge base. And actually you can have a much more interactive experience. Video games is another clear entertainment space. And in the other enterprise use cases, the use cases are unbounded. So sales agents: every single one of our account execs at ElevenLabs has a virtual version of themselves to do scheduling. And so when they speak to a customer, they send a follow-up link saying, "If you enjoyed the conversation, let's keep chatting. Here's virtual me." And that agent is connected to their calendar to input schedule follow-up appointments and calls. Looking even at the demos we saw earlier today, imagine if, instead of having to send the email to Matt's automated flow, actually you could just ring that same LLM that's powering the automated emails, get an immediate response from somebody that sounds like Matt saying, "Hey, these are the numbers as I can see them and I'm going to send you an email follow-up with a link to go and check the

[28:11] **Alex Holt:** I'm really excited that everybody here has probably got a load of ideas as to how this might be useful. And to ensure that you'll get a chance to play with it as a part of the builder sessions later over the course of the two days, everybody here is going to be able to access ElevenLabs with a free subscription for the next three months. And so we're giving everybody around $70 worth of credits to play with, to build over the next few days and to build on after. And so there's information that will be available on the Foundry stack as to how you can get access to that. And we set up a template so that you can get running building with ElevenLabs and Palantir Foundry very, very quickly by just downloading from one of our community resources. So really excited to see what you guys build. I'm going to be on hand, or we're all going to be on hand, to help with any of the setup and integration with ElevenLabs and with voice as a modality from Foundry. And excited to see where everybody builds. Thank you very

## Key facts
| Fact | Value | Time |
|---|---|---|
| ElevenLabs founding year | 2022 | 01:24 |
| ElevenLabs user reach | Tens of millions of users; users at over 50% of Fortune 500 companies | 02:02 |
| Voice library size | Over 5,000 voices | 04:23 |
| Production support agent "Alexis" | Answers hundreds of user queries every day | 12:02 |
| Insurance and healthcare use cases | Insurers with mandatory compliance laws to answer phone calls; patient scheduling; customer service | 15:26 |
| Demo patient and test | Anna Grant, cholesterol test, scheduled March 2, 2025 | 20:13 |
| Demo call identifiers | Member number 5678, CPT code 82465 | 19:35 |
| Authorization result | Authorization number 1237890; approved date range March 2nd through March 5th | 20:39 |
| Transcript use | Extract authorization number and dates from the raw ElevenLabs transcript; run evals on user happiness and whether questions were answered | 21:47 |
| Failure case | Patient information not found; insurer wants a full authorization packet sent to its office email address; failures written back to the Ontology | 22:25 |
| Call orchestration | Twilio conference call with both the AI agent and the insurance provider; Foundry action backed by a TypeScript function | 23:42 |
| Implementation size | A few hundred lines of code | 25:36 |
| Attendee offer | Free ElevenLabs subscription for three months, around $70 of credits | 28:11 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:08 | I have I love you. I have I love you. I to know. | (removed) | low | Unintelligible opening noise before the talk starts; no certain reading, so omitted from the Transcript |
| 00:08 | Palunteer Foundaries ontology | Palantir Foundry's Ontology | high | Product and company names; "Foundries" is a recognition error for Foundry |
| 00:08 | 11 Labs / 11's labs / 11 Lab's | ElevenLabs | high | Company name, all occurrences |
| 00:46 | Palunteer / Palanteer / Palance | Palantir | high | Company name, all occurrences |
| 05:39 | LM | LLM | high | Large language model, all occurrences (05:39, 06:15) |
| 06:15 | DevCom | DevCon | high | Event name |
| 10:46 | full RM response | full LLM response | medium | Context is the agent being cut off while speaking an LLM response |
| 12:02 | conversation IO widget | conversation IO [?] widget | low | Likely a Conversational AI widget but not certain, so raw wording kept |
| 14:59 | Hun | Helen | high | Host handoff; the speaker introduced herself as Helen and replies "Thanks, Alex" |
| 19:08 | offic | offic [?] | low | Garbled phrase before "button"; raw wording kept |
| 19:35 | me number | member number | high | Repeated correctly as "member number 5678" later in the same call |
| 19:35 | anagram grant | Anna Grant | high | Patient name stated earlier at 17:51 |
| 23:02 | any pop | any pop [?] | low | Garbled phrase before "to my ElevenLabs dashboard"; raw wording kept |
| 23:42 | website connection | website [?] connection | low | Possibly a different term, not certain, so raw wording kept |
| 24:21 | workflow builder / workshop / ontology SDK / AIP logic / automate | Workflow Builder / Workshop / Ontology SDK / AIP Logic / Automate | high | Canonical product names (casing) |
| 25:36 | Foundar's ontology | Foundry's Ontology | high | Product name |
| 27:34 | accounting execs | account execs | medium | Sales context ("sales agents ... scheduling") makes "account execs" the likely wording |
