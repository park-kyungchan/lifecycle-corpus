---
event: devcon2
index: 3
video_id: V8z6G-X486I
title: "Product Launch: Eval-Driven Automation in AIP | DevCon 2"
url: https://www.youtube.com/watch?v=V8z6G-X486I
duration: 18:32
session_type: product-launch
speakers:
  - name: Matt Hawes
    role: leads some of the AIP engineering teams in product
  - name: Austin Czarnecki
    role: works in the product organization, leading work on connectivity
products: [AIP, Foundry, AIP Logic, AIP Evals, Automate, Ontology, Workshop]
organizations: [Google, AT&T, Jira]
summary: Matt Hawes and Austin Czarnecki demonstrate an end-to-end workflow that automates draft replies to customer order-status emails. They announce event listeners in data connection (Gmail via Pub/Sub) and streaming support in Automate, build the reply with an AIP Logic function that pulls context from the Ontology, test it with evals using an LLM as judge, and trigger it with an automation. They close the loop by diffing the LLM-generated draft against the email actually sent as implicit feedback for future evals.
keywords: [automation, event listeners, data connection, pub/sub, streaming, aip logic, evals, llm as judge, ontology, automate, feedback loop, workshop, email drafts, jira]
source: palantir/raw/talks/devcon2/devcon2-03-V8z6G-X486I.md
corrections: 17
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Eval-Driven Automation in AIP | DevCon 2

## TL;DR
- Data connection now supports event listeners; for Gmail, Pub/Sub can push inbound email to an endpoint that streams data into Foundry, and the demo environment for the build sessions has it.
- Custom listeners are planned for the near future but are not ready yet.
- Automate now supports streaming: conditions can be set on streaming object types, and also directly on streams (for example raw Jira event payloads), so a Logic function can run on raw incoming data without pipelining.
- An AIP Logic function finds the relevant customer with an LLM and tools, traverses the Ontology for order data, and writes a draft response that is placed back into the Gmail inbox.
- Evals test intermediate steps (expected most relevant order) as well as the final email, using an LLM-as-judge Logic function because LLM output is non-deterministic.
- Feedback is captured implicitly by diffing the LLM-generated draft against the email actually sent, which can feed future eval test cases.

## Outline
1. [00:06-01:23] Introductions and agenda
   1.1 [00:06-00:44] Speaker introductions
   1.2 [00:44-01:23] Agenda and demo approach
2. [01:23-03:14] Scenario: automating replies to customer emails
3. [03:14-05:50] Event listeners in data connection
   3.1 [03:52-05:08] Gmail Pub/Sub listener setup
   3.2 [05:08-05:50] Other supported listeners and custom listeners
4. [05:50-08:23] AIP Logic function that drafts the response
   4.1 [06:28-07:44] Customer lookup, Ontology traversal and draft prompt
   4.2 [07:44-08:23] Debugger and run logs
5. [08:23-10:58] Testing the function with evals
6. [10:58-14:10] Automate and streaming support
7. [14:10-17:22] Closing the loop: capturing feedback from production
8. [17:22-18:32] Recap of the workflow

## Transcript
### [00:06-00:44] Welcome and introductions

[00:06] **Matt Hawes:** Thank you very much. Welcome, everyone, to the first of our product launch sessions. This product launch session will be focused on Automation in AIP and Foundry. To kick things off, I just want to do very brief introductions. To introduce myself, I'm Matt Hawes. I started off working at Palantir about seven and a half years ago in our commercial space, starting some of our business out in South Korea and in the Middle East, and have since moved into product, where I lead some of our AIP engineering teams. I'll let Austin introduce himself.

[00:06] **Austin Czarnecki:** Yeah, hi everyone. I'm Austin. I started at Palantir just over eight years ago, also started in our commercial business over in Europe, and since around 2020 I've been working in the product organization leading all the work on connectivity and connection.

### [00:44-01:23] Agenda and demo approach

[00:44] **Matt Hawes:** Nice. So what are we going to cover today? Well, I'll do a very brief introduction of the workflow that we're going to use to demonstrate some of these features, and then Austin will be leading us through a demonstration. We'll call out as we're going, rather than giving you a bunch of slides on what new products, we're instead just going to put them into context in a workflow and then call them out as we show new products. We'll then do a bit of a recapitulation to show what we've seen, and then, not to steal Ed's thunder, in the next session we'll see a lot of this stuff in production. So let's kick things off by, sorry, can we slide back one? In fact, switch to the laptop would be great.

### [01:23-03:14] The scenario: automating replies to customer emails

[01:23] **Matt Hawes:** Awesome. So we're going to take on the role of a supply chain manager at a manufacturing company. What I want to be doing in my day-to-day is improving the efficiency of my supply chain, brokering new deals with suppliers, and so on. What I actually end up doing is responding to a lot of emails, specifically a lot of emails from customers. You can actually see my inbox right here. My inbox contains various different questions of: can I cancel my orders, what's an update on my various orders, all of this kind of stuff. This is not my core competency, and so what I instead want to be doing is my real job, and the goal of this automation is going to be: can we automate responses to these emails?

[02:01] **Matt Hawes:** So you'll see I've just sent one. Perhaps you could open it up, and maybe zoom in. It says, what is the current status of my orders? So how are we going to come up with an answer to this question? Well, we're going to use a bunch of different products in AIP to try and automate the response, and I'm going to hand over to Austin to talk a little bit about that. You can also see the drafts that have previously arrived; you can probably imagine we've practiced this a few times. In the time that we're talking, what's going on in the background is that in AIP we've actually already set this up, so we want to show you the result of this, and that's actually just come up on the screen now.

[02:37] **Matt Hawes:** I don't want to, like, under, I don't want to undersell this, right? It seems like kind of magic what's happened here, but a draft has popped into my inbox, and this draft is fed with the information from my Ontology that answers the question about the orders. So you can see, and Austin, I don't know if you can see this, zoom in slightly there, this is not some platitude-filled response from ChatGPT online, right? This is a contentful response. It contains my orders, it contains the order dates, the details, the status, etc. That's the thing I really want to emphasize here, and we're going to spend the rest of the demonstration talking about how we achieved this, and I'll hand over to Austin to start walking us through that.

### [03:14-05:50] Event listeners in data connection

[03:14] **Austin Czarnecki:** Yeah, so let me jump over. I'm going to just show a solution diagram and zoom into this. I'm not going to talk through the whole diagram right from the start, but I'll start off over on the left. I think the first step when you think about how to automate this kind of workflow is, first of all, how are you going to give AIP access to the emails? Obviously, if you were thinking about having a new employee or an intern or someone working on this inbox and trying to answer emails, you need to give them their email account, you need to give them access to the data. And so this actually brings me to the first cool new product thing that I wanted to announce, which is support in data connection for event listeners.

[03:52] **Austin Czarnecki:** The idea here is that for something like Gmail, you can actually pretty easily stream data using Pub/Sub from an email inbox to another platform, and historically that wasn't something that you could just point at Foundry and start pushing data there. That's something that we now support. So I'll just show you really quickly the listener that I have set up for the inbound emails. Part of the reason why I wanted to use a listener for this is because I want the emails to come in really quickly, and I want to be able to push that to a stream. So what we have here is a listener that I've provisioned that gives me an endpoint where I can plug that into the Google Cloud Console and have Pub/Sub start pushing data there. I've activated it, we can see our inbound messages coming in, and just to show you really quickly, this is the Cloud Console where I've set this up. It's actually super simple: just copy the URL over here and hit save, and the data is flowing. So for something like this, where I want the drafts to show up as quickly as possible, something like event listeners is really handy for that.

[05:08] **Austin Czarnecki:** I'll also just show really quickly some of the other kinds of listeners that we have, in case people are interested in using them. So we just come over here. This is available, by the way, on the environment that you're going to be using for the hacking over the next couple of days. So these are the ones that we support today. We're actually really excited as well to support custom listeners in the near future. It's not quite ready yet, but this covers a huge amount of surface area for the kinds of automations and integrations that people are interested in doing already. If you see anything on here that sort of sparks your interest for your build sessions later, then definitely, if you're having trouble setting it up, come find one of us and we can help.

### [05:50-08:23] AIP Logic function that drafts the response

[05:50] **Austin Czarnecki:** All right, so we've given AIP access to the data. Now we need to tell it how to actually craft a reasonable email response, and what we're using for that is something called AIP Logic. I'm doing a little bit of pipelining here, just because the data that comes in from Google doesn't have the actual email content, so I need to enrich and call some of their APIs. I'm not going to go into detail on that; you can read the docs from Google if you need. But the main business thing here is this logic function, and the logic function is going to be combining a bunch of stuff. We're going to talk about all these different things that are happening around it, but before we do that, I just want to maybe, Matt, can you introduce Logic for people who haven't seen it, and then we can talk through what this logic function is actually doing to produce a reasonable email response.

[06:28] **Matt Hawes:** Sure, yeah. If people haven't seen Logic, you can think of Logic as like a low no-code function builder for interacting with LLMs, and I'm going to walk you through this function that you're seeing on the screen now. So the very first thing, and maybe zoom in one level just so people can see a little bit better, the very first thing is the inbound email, right? This email has arrived. First thing we're going to do is call an LLM to try and figure out what is the relevant customer for this particular email. We can do this a few different ways. It might be easy, right? The email might be on our system, maybe they're sending it from a different email, we can look up their name, etc. So we're using an LLM enriched with tools to find out the relevant customer.

[07:06] **Matt Hawes:** Once we've got that, we can then start to leverage the full depth and breadth of our Ontology to traverse all of those links and pull in a bunch of extra information, and that's what these subsequent blocks are doing. They're pulling that information in, formatting it for an LLM, and as we go down, right to the very bottom, we can actually start to write our email. So if you expand out that one, you can see the prompt is pretty simple here: write a draft response to the email, and just let the LLM do the work based on the contextual information that has been retrieved from the Ontology. Cool, let's see that running. Actually, Austin, perhaps we can run an example. Maybe we can even run the example that we received. What was the email that you just sent?

[07:44] **Austin Czarnecki:** Can I get an order update? Yeah, this one.

[07:44] **Matt Hawes:** Nice. So what you're seeing here is the debugger, and this is the back and forth between the LLM and its tools, showing all of the different tokens coming back. This is really a developer tool, both in development and also in production, because we capture full logs from everything that's happened. So if something goes wrong, if it responds badly to an email, you can figure out what were the prompts, what went wrong, and how should we improve it. And, yeah, Austin's showing the previous run, so this is the one at 9:23 a.m., the one that ran on the email. This is a pretty good start, right? Okay, we've pulled data into Foundry

### [08:23-10:58] Testing the function with evals

[08:23] **Matt Hawes:** using event listeners. We've come up with a way of crafting a pretty sensible response. Is it time to bring it into production? Almost, right? But we've only run one example through this, and a great thing to do next is to try and think about how can we test this, how can we use evals to make sure that we have confidence in the function. To extend the analogy here, I think of evals as a way of proofreading what the LLM is producing, right? I want to have confidence that my new employee is answering the emails in a way that I'm happy with, that it represents my business externally in the way that I want. And I think in this case, what I really want to do with this function, I can test it manually against a few different inputs, and I'm confident that it's producing reasonable responses, but I want to extend that confidence across a broader range of emails that are going to come in and that this thing needs to produce responses to. So, Austin, you pulled that one up, and I can give a very brief overview of evals. This is probably a pretty overloaded term by this point within AI, even outside of Palantir, but you can think of evals as essentially a testing framework for your LLM functions, as Austin was saying, to sort of proofread their responses. We've got that showing on the screen here right now, and you can see each line of this is a test case, and each column is a different parameter of that test case.

[09:39] **Matt Hawes:** The first one is obviously the inbound email. The next one over is the expected most relevant order, and I'm particularly keen on this because this is not the final response from the LLM, right? It's what the LLM thinks is the expected order before it even writes the email. This is allowing us to check intermediate stages of our LLM function, because if it's not even got the right order or the right customer, there's no chance that it's going to write the correct email, so we're kind of checking every step of the process. And then finally we have a key detail column, which is sort of a summarization of what the email should contain, and we're using that together with an LLM as judge to compare: does the email contain that content? This is where evals get kind of different to, say, traditional unit tests, because we're using LLM functions, so the output is going to be non-deterministic. If we just do an exact string match, again, speaking to a crowd of developers, you guys are probably very familiar with what I'm talking about here, we need to try and find other ways of evaluating the response. What Austin is showing right now is actually another logic function used for evaluating the output. You can see in the prompt here: determine if the key detail is mentioned within the provided email. So this is checking to see whether the response is accurate or not.

[10:18] **Matt Hawes:** You should also, later on, we're doing the canary sessions, and the canary sessions will actually focus on this logic function you're seeing now. So if you want to learn how to build evals on top of this kind of stuff, we'll be using this example, and Colton will be walking us through how to do that.

### [10:58-14:10] Automate and streaming support

[10:58] **Matt Hawes:** Awesome. And now that we've got confidence in our LLM function, we can start to think about automating it, right? We can start to think about bringing this into production, and I've kind of led into what we're going to be using for that: AIP Automate. Austin's going to walk us through how we can use Automate, while he is pulling it up. You can think of Automate as a way of making your Ontology more dynamic, living and breathing, which I think is a quote I stole from Ed from AT&T. It's allowing you to monitor changes to your Ontology, so, for example, when a condition is triggered, this could be a time-based condition, an edit to your Ontology, you can trigger various different effects, including that logic function. So, Austin, if you'd like to walk us through how we can do that.

[11:37] **Austin Czarnecki:** Yeah, and I think automation is a big theme of DevCon, and it wouldn't make sense for us to do a product launch presentation without talking about some new features in Automate. For folks who have used it before, you'll be familiar with what's possible. I'll just very quickly talk through what's happening here. As Matt mentioned, automations have a condition for when you want them to trigger and something that you want to happen off the back of that automation. In this case, it's a very simple, straightforward automation. Whenever there are new changes to our inbound emails, we're triggering the logic function that writes and puts the draft response back into our Gmail inbox. This is the logic function we were just looking at, and one of the things to point out here, on the new product feature side of this, is the announcement of streaming support in automations.

[12:54] **Austin Czarnecki:** One of the things that helped make this as fast as it was, to see the draft show back up in Gmail, is the fact that this automation is running continuously and our inbound email Ontology object is backed by a stream, and so you're now able to set up conditions on streaming object types. We're not showing this here, but it's actually also possible to set up conditions directly on streams. One of the reasons for doing that, let's say, for example, you don't want to deal with a streaming compute and you don't need to transform the data at all. Actually, in preparation for this I was building an example with Jira automation, and with Jira the payload from the inbound event actually contains all the information that you need, so you can actually write an automation and run a logic function directly on the raw data coming in without having to do any pipelining. So we're really excited for people to use this. Again, this is something that you can use over the next couple of days as you're building out your projects, and definitely come talk to us if you have comments or feedback about new features in automation.

[13:32] **Austin Czarnecki:** One other thing to point out about these automations, again for people who haven't used it before, is that you have this visibility into what the automation is doing over time, and that sort of observability aspect is another thing that you need in order to have confidence deploying these end-to-end automation workflows into production. So not only are we checking that the logic function is performing the way that we want, but we're also keeping track of how the end-to-end automation flow is being triggered and what's happening with that. We can actually see exactly which object triggered this automation and was passed into the function, and, as we showed before, we can go into Logic and take a look at exactly what was going on there.

### [14:10-17:22] Closing the loop: capturing feedback from production

[14:10] **Matt Hawes:** And I think that's actually a really good segue to what I see as the final stage of this workflow, which is that we've built it, right, and we've now put it into production using Automate, but we still want to close the loop. What I mean by closing the loop is: we popped a draft into Austin's inbox, and this draft is not quite right, right? I don't know if you saw what Austin just deleted there, but there were some internal details that weren't quite right, didn't really match with the response, so we're going to want to delete that before we send it. Maybe I don't want to invite them to reach out about additional information.

[14:47] **Austin Czarnecki:** Yeah, maybe we don't want to invite any more questions, so let's just, let's say we're done now, so we can send that.

[14:47] **Matt Hawes:** And I'm sure all developers here are familiar with how difficult it is to get feedback from your users. They're busy, right? They don't want to be telling you, they don't want to be clicking the thumbs up, thumbs down button within your application. One thing that's really interesting is how can you capture feedback, how can you capture evals from your production workflow, and I think that you can do that in a way that's very implicit, and you'll see that again with Ed in the next session. What we're doing here is we're able to take the draft that the LLM generated, take the response that we actually sent, diff those, and use that to say, okay, well, what was wrong here? Let's use that as an evaluation going forward, and that creates a feedback loop that allows you to improve the quality of your LLM applications over time. And Austin has a very simple differ and Workshop pipeline set up, perhaps you can walk through that.

[16:05] **Austin Czarnecki:** Yeah, exactly. We didn't talk about this before, but one of the other things that this logic function is doing is writing back to the Ontology the proposed draft email that we're going to send and that we put back into Gmail. The really cool thing about this workflow is that, from the perspective of someone who's used to responding to emails in this inbox, it makes their life immediately easier. They can keep doing their job the same way they were doing it before. If they need to look up some information, double-check something, they can still do that, because initially, when rolling this out, maybe we don't have the confidence to have the LLM automatically send the email. So we're putting these drafts, we capture the drafts, we capture the sent emails, and I'm just going to quickly pull up the draft identifier for the

[16:43] **Matt Hawes:** So Austin's just going to show us an [?] of how we compare these various different things.

[16:43] **Austin Czarnecki:** So this is just a simple identifier for that draft, and we've built a very, very simple Workshop app that allows you to compare these.

[16:43] **Matt Hawes:** Now, in reality, what you would do is have those potentially feed back directly into your evals, figure out whether you can review each one and sort of say, well, okay, is this a good candidate to use as a test case?

### [17:22-18:32] Recap of the workflow

[17:22] **Austin Czarnecki:** Yeah, exactly. So this is the draft email that we produced. You can see we deleted a couple of sections when we actually sent it; we see that over on the right. We didn't fully build this out quite yet, but the workflow that you would want here is some way of taking this natural exhaust of people continually doing their workflow and feeding that back into the overall system, such that maybe eventually you're confident enough, for a certain class of emails, to just send them automatically. Yeah.

[17:22] **Matt Hawes:** Cool, awesome. And with that, can we switch back to the slides, because I'd like to sort of recapitulate what we've achieved here. First, we used event listeners to connect Foundry and AIP to our email inbox. Then we set up an automation that can monitor that stream in real time to trigger a logic function that authors that email, using the depth and breadth of my Ontology to create a response. I then used evals to make sure that the response was accurate and suitable to send to a customer. And finally, I encoded a feedback loop to make sure that my product is getting better over time as more and more emails get sent.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Matt Hawes started at Palantir | About seven and a half years ago, in the commercial space (South Korea, Middle East) | 00:06 |
| Austin Czarnecki started at Palantir | Just over eight years ago, in the commercial business in Europe; in the product organization since around 2020 | 00:06 |
| Demo persona | Supply chain manager at a manufacturing company answering customer order emails | 01:23 |
| Launch: event listeners in data connection | Gmail data streamed via Pub/Sub to a listener endpoint; available in the hacking environment | 03:52 |
| Custom listeners | Planned for the near future, not yet ready | 05:08 |
| Logic function steps | LLM finds the customer, Ontology links traversed, LLM writes the draft | 06:28 |
| Debugger | Shows LLM and tool back and forth with full logs, in development and production | 07:44 |
| Evals test case columns | Inbound email, expected most relevant order, key detail | 09:39 |
| Eval judge | Logic function checking whether the key detail is mentioned in the email | 10:18 |
| Canary sessions | Will walk through building evals on this example (Colton) | 10:18 |
| Launch: streaming support in Automate | Conditions on streaming object types and directly on streams | 12:54 |
| Jira example | Jira event payload carries all needed information, so a Logic function can run on raw data without pipelining | 12:54 |
| Feedback loop | Diff of LLM draft against sent email used as a candidate evaluation | 15:26 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:06 | Matt hores | Matt Hawes | high | Name given in the video description (Matt Hawes) |
| 00:06 | at P | at Palantir | medium | Truncated company name; speaker is introducing his time at Palantir |
| 00:06 | paler | Palantir | high | Company name misrecognized |
| 00:44 | Ed Thunder | Ed's thunder | medium | Idiom "steal someone's thunder"; Ed presents the next session |
| 02:37 | unell | undersell | medium | Idiom "I don't want to undersell this" |
| 03:52 | Pub Subs Pub subub / pubsub | Pub/Sub | high | Google Cloud Pub/Sub, named with the Google Cloud console |
| 05:50 | AIP logic | AIP Logic | high | Canonical product name |
| 07:06 | antology | Ontology | high | Palantir term; recognition error |
| 08:23 | eventness | event listeners | medium | Context: the talk announces event listeners in data connection; "eventness" repeated at 17:22 |
| 09:01 | outside of paler | outside of Palantir | high | Company name misrecognized |
| 09:39 | LM function | LLM function | high | LM is an LLM recognition error ("llm" elsewhere in the same talk) |
| 11:37 | AT&amp;amp;T | AT&T | high | HTML entity artifact; company name |
| 13:32 | entend automation workflows | end-to-end automation workflows | medium | Recognition error for "end-to-end" |
| 14:10 | endend automation flow | end-to-end automation flow | medium | Recognition error for "end-to-end" |
| 16:43 | Workshop up | Workshop app | medium | "a very very simple Workshop app that allows you to compare these" |
| 16:43 | an of | an [?] of | low | Word missing or garbled in the captions; left unresolved |
| 17:22 | eventness | event listeners | medium | Same recognition error as at 08:23; recap of the event listeners step |
