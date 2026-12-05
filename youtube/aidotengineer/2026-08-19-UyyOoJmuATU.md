---
title: "Healthcare’s Agent Bytecode: X12 as the Harness for AI Agents — Vasant Kearney, Onlay"
channel: "AI Engineer"
video_id: "UyyOoJmuATU"
url: "https://www.youtube.com/watch?v=UyyOoJmuATU"
upload_date: "2026-08-19"
duration: "20:25"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# Healthcare’s Agent Bytecode: X12 as the Harness for AI Agents — Vasant Kearney, Onlay

[00:01] [music] Hey everybody. How's everyone doing today? Good. So, this is a bit about my background. I think it's always really good to learn what the audience background is, if it's more on the technical side, which I know this conference is, healthcare side.

[00:32] Let's get a quick show of hands to see who who here is on the healthcare side? Ooh, wow. That's a lot of you. That's more than I expected. Wow. Okay. And who here is on the technical does agentic workflows? Wow. Okay, overlap. All right, that should be expected at this conference. Who here has models running right now somewhere doing some work? Wow. It's like the whole audience. Okay. All right. So, I know who I'm talking to. Wonderful. This is the right crowd.

[01:03] So, what is the goal of this? Like if we're working in healthcare and we're doing some agentic workflows, we have to keep in mind the goal. And that goal, at least from my perspective, is to drive the overall costs down. So, in this talk will be about insurance costs specifically, the cost of of interacting with insurance, um but also to improve the patient

[01:34] experience because insurance relates back to the patient and how they experience the whole process. So, let's keep that in mind when we're solving problems. I know that if we're on the technical side, we like to get really experimental with things and get excited about just the the technology itself, but has to be grounded in one of these two concepts. It's a little trip down memory just starting from this long journey of AI, machine learning, and where we are

[02:06] today. And we're obviously going to talk about the last point, this agentic execution layer. But we can see this evolution from the neuron convolutional neural networks, large scale unsupervised learning back in 2011, 2012, then the introduction of attention is all you need. Uh one of my favorite titles for a paper, the introduction of the the transformer. Then we go into this modern chat interface with these large language

[02:37] models. And then finally with the Claude codes, the codexes, and our system internally and a lot of systems, you have open Claude, Hermes agent, all all that kind of stuff, which really brings into the into the picture this execution layer. So we're going to be talking about how to do this execution layer safely and reliably in healthcare. So let's think back to some of the

[03:08] earlier examples of like getting really excited about some AI technology and then realizing it has all these little bits and pieces which make it a lot more trickier than maybe it is is obvious at first. So like you have a check and you want to cash it. You want to deposit it into your bank account. Um you might say, oh, we have solved the handwritten digit problem. We can recognize digits from 0 to 9, right? Wow, oh oh. So now we're ready to um deposit this check into this person's

[03:40] account and transfer money. Well, not quite because as you dig in a little bit deeper, you see that you have to identify all sorts of characters in the check. You have to make sure it matches up with all these other pieces of the infrastructure. You have to make sure that it is um that it is um going to the target account that you're interested in. So, parts of this can be thought of as as the harness. Um, in claims we have similar challenge

[04:13] that there's a lot of these little AI steps involved in fulfilling that whole patient journey of eligibility to getting the insurance company to deposit money in the provider's bank account. A whole bunch of little steps and we have to make sure that we're safely doing this, that we're operating like in these tight these strict confinements. So, another thing that comes up just

[04:43] sort of setting the stage is that um multimodal context in comes up very frequently with claims. So, you might have an image and it might seem like at at first for cost reasons or something else that you'd want to take that image and reduce it down to the findings like here's the anatomy in the image and maybe even extract some geometries from that anatomy. Here's pathologies and then you would take that and then

[05:13] combine it with some other machine learning with some other data in a different downstream machine learning model like um EHR and that might make sense from a cost perspective and also just like model capabilities. Um, but in a lot of situations it you lose context. So, it might be that you're extracting all this information and missing something that relates to some downstream procedure that you didn't that wasn't the upstream

[05:46] model wasn't aware of it. So, that introduces this concept of just multimodal processing. So, uh uh another place this comes up in healthcare but not related to anatomy or anything like that is desktop use. You can see that sometimes you know things are buttons or or or you know, might have some shapes that are only obvious when you do this multimodal.

[06:16] All right, what is the agentic execution layer? So this can this can take on a lot of different forms. It is the ability of this model to take actions. So it might be you're starting out with um database queries. And let's say it's just completely open. You're querying the database, you're finding your schema, you're figuring out what this what the data looks like. And then it might even

[06:47] have access to your code. So then you're querying your code with respect to your data. Uh and you might actually in our system or other systems, you might be making insurance transactions. You might be making a phone call. You might be looking at a web portal. You might be interfacing with an EHR. These are all actions you can take. And some of these actions have right implications. If you're interfacing with different PMSs, you're going to the desktop, you can have at least user logs

[07:17] at the minimum. Uh and then the next concept is memory. So cloud code or codex, they use local memory. They write to your desktop. In enterprise healthcare, we can't really do this, so we do memory in a database just so we have that logical separation. Now important concept here is that when you're introducing new and improved better models, more sophisticated, more

[07:48] parameters, you can't you can't just replace the model and assume it's going to be better. It's different, right? It's a it's a on certain Evals, it's a better model as measured by these different metrics, but it doesn't necessarily mean it's better right for all the situations that you want it to be better at, because of the way you've designed your system. So you really have to redo everything from scratch. Um, just make sure your evals, your testing, your validation is all set

[08:19] up so that you can introduce these new models and not break your system. So this concept of harness, different groups have different definitions of this, so I'm going to use a super broad definition here, which is like all the different nuts and bolts that that surround this agentic reasoning. And that is the con

[08:50] this concept of memory that we discussed, the different tools, the checks, the permissions, the handoffs, the evals. Um, but also in the context of healthcare and claims, it's X12. So just like we have these old school languages or formats like Cobalt um or other stricter, maybe strict languages, TypeScript, um LLMs really thrive. They work well in

[09:21] when they're confined. They have clear um limited values that they can predict. And X12 is exactly this. So it provides this underlying structure, this contract between what you're trying to communicate and the insurance company. So when you're reasoning in this in this healthcare, your your objective is to do something

[09:51] handle a claim or research your EHR with respect to claims. It might be that you have like 50 steps or something like that. There's a lot of different steps. And so you can um you at at each of those steps as you make mistakes, those mistakes can propagate down your system. Um, and so it's very good to have something grounded that can be rejected too. So if you have a really strict guard rails, you can reject something

[10:21] that happens that's incorrect. So with your reasoning over let's say the previous example 50 steps that and they're multi-modal. You're considering images and everything like that. That can get really expensive. It can also take a really long time. And folks might not want to wait. You know, it could be too expensive and people don't want to wait that long. And each time each step is a opportunity to introduce an error and you can have

[10:52] problems. Uh, but if you hard code your whole system, you say we're you're going to throw out this whole agentic process, you limit yourself or your code can explode to be just unmanageable. So now all of a sudden you just have this crazy bloat and you have to have this giant engineering team which poses its own problems. Um, so what we want to do is strike this balance between what we should be completely free like um with just pure agentic reasoning

[11:24] and execution and what is hardcoded. So we do that internally with introducing memory just this uh partner level memory um organizational organizer memory and user memory. So we say if a user we find people in in multi-site health uh organizations, they tend to do the same thing day after day. And it might be if they mention a few words, oh, they usually do eligibility and they usually

[11:56] do it within this context. They probably mean this, right? Where another user they probably mean that. So we want to be really careful here because as you introduce memory, you also persist in memory across chats across days. You also introduce bias. So maybe that person doesn' want to do the exact same thing that they did yesterday, and now you steer them to do the exact same thing they did yesterday. That's a problem. So you want to strike a balance somewhere in there, and you want to make sure that the you any user

[12:28] can break out of this. So for folks that are unfamiliar with the whole claim life cycle, it's many steps. So each step does have an X12 correspondence with it, starting with the schedule when let's say you're showing up to the doctor's office before you even show up. That's insurance starts then. Um when you're getting treated, that also relates to insurance, what you you

[12:59] know the different procedures that you are a candidate for depending on your insurance. Um your documents, sometimes the X-ray itself is the document, and you would send proof of that in, submitting the claim, and then finally getting the payment in the provider's bank. So this I think this concept is a little bit I found it to be obvious in retrospect,

[13:30] but let me talk you through it. Maybe you find it's it's uh interesting or not, but if you're calling an insurance company uh that is that boils down to a transaction, an X12 transaction. You'd say, hey, this is the patient I'm talking about. Great. That's a like an eligibility request, a 270. Oh oh I need to do you're requesting a claim status or whatever it is you're doing. That has an X12 grounding.

[14:01] Um and that is the whole concept here, this this X12 harness. So you call the insurance company, you have an agent interact with the desktop, you have an agent interact with the browser, um your imaging system. That's the 275 and um and in your insurance, your bank, your ACH. So, that's not X12, but still that's structured uh transaction.

[14:32] [snorts] So, this is just a reiteration of these different transactions. And the other beautiful thing about it, it's not you know, it can you ask an agent to do something. Let's say you're agentically programming or let's say you're just you're you're programming how you know, maybe half the companies I spoke with here um still program today just everything by hand um and they use these Cloud Code or Codex for research. If you look up any of these

[15:02] transactions, they're all public. Like this is not the beautiful thing about this is like this is not my schema. If you ask agents to make a schema for you, you're going to get like all sorts of stuff. But now if we ground it in something standard, you can look up all of these and you would know just right off the bat my schema. Let say you're a new engineer coming in like you know. So, X12 is a

[15:33] is uh a system of rules and it doesn't mean that when an insurance company gives you an X12, it's true. So, that concept is uh it when an insurance company tells you something, it's coming from different teams potentially. They can have an engineering team that's it could be even a different company. A different company that the insurance company contracts out design their web browser, their phone system, or their

[16:03] X12 layer um or their fire. And uh we have to understand that there's no ground truth. They also within all these systems they can they can all actually agree on the wrong information as well. Like let say they all say this patient is covered. All three you you call them, you look in the browser and the X12 and they all say yes this patient is covered and then you treat the patient they say claim is denied due to the patient wasn't covered during that time. So they can all disagree but sometimes

[16:36] you'll learn some idiosyncrasies of the different payers that some of these systems are more reliable than others. But regardless of if it originates as an X12 or not you can boil all those transactions down to your own internal semi correct X12 correct until downstream evidence proves it otherwise to be incorrect. So just a little bit more on that. So any of the X12 any of the information coming from the insurance company

[17:06] anytime can be wrong and can be updated later. So have fun. This is just an example of what it would look like if you're in that patient journey. You're you're trying to figure out how much you would pay as a patient up front and it's very important for your experience going to the doctor. And then the different treatments that you have in that clinic

[17:37] can Yeah. The different treatments that you have in that clinic can be the evidence that you need like you might get a CBCT. Well that those images and the slices of those images might be the evidence that they're asking for. So ultimately if you're delivering that treatment you're sending that claim that claim is like a receipt of what you did.

[18:08] I did this like here's the invoice right like you send it to the insurance company this invoice and they would pay you back. So that is your ultimate like contract of you're saying you did this work it's sealed Um, and now the ball is at the insurance company's court. And just a little bit about this progression of the claim from you're sending it, you're getting some acknowledgement, it has like the syntax is right with that 999. The status has

[18:41] been updated. Hey, cool, we received it. Um, maybe you call them and you verify if the status didn't come in. Then you have this EOBs 835 receipt of payment. And then we're getting to the end of this uh this talk here, but I think that you know LLMs I'm fully AI pilled, right? But we want to make sure that we introduce

[19:13] lo um large language models, small tiny models in a very skeptical conservative way. So being AI pilled is great, um but you should also be very AI skeptical. Like um these things they make mistakes and it's not even you can't even say they make mistakes, like we make mistakes designing them. We might set them up to fail. So we have to be very skeptical of them and we have to use them in a way that's also cost effective. You can't throw

[19:43] I mean you don't you don't want to use an overpowered over expensive model because then if you're going back to if you're reducing costs or not, let's say it's ends up being super super expensive to deliver one of these routine things that need to be done a thousand times a day. You definitely don't want that. All right. Thank you very much.

[20:22] [music]
