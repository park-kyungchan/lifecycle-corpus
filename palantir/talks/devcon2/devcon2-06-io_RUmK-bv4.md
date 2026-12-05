---
event: devcon2
index: 6
video_id: io_RUmK-bv4
title: "Product Launch: Media, Real-Time Updates, and Expressive Compute in OSDK | DevCon 2"
url: https://www.youtube.com/watch?v=io_RUmK-bv4
duration: 10:14
session_type: product-launch
speakers:
  - name: Christopher Jeganathan
    role: Group Lead
  - name: Landon Carter
    role: Group Lead
products: [Foundry, Ontology, OSDK, Automate, Workshop]
organizations: []
summary: Two Palantir group leads present new Ontology and OSDK features. J demonstrates media upload and display in OSDK and WebSocket-based real-time object set watchers in a receipts app, then replaces a multi-request aggregation report with a single load objects call using runtime derived properties. Landon explains the motivation for runtime derived properties and previews upcoming work: media set thumbnails in OSDK, a state-management library with multiplayer and optimistic updates, and derived properties defined in the Ontology and Workshop.
keywords: [osdk, ontology sdk, media, media sets, object set watchers, websocket, real-time updates, runtime derived properties, aggregations, search arounds, load objects, automate, typescript, workshop]
source: palantir/raw/talks/devcon2/devcon2-06-io_RUmK-bv4.md
corrections: 16
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Media, Real-Time Updates, and Expressive Compute in OSDK | DevCon 2

## TL;DR
- The Ontology SDK (OSDK) is a generated SDK available in TypeScript, Java and Python, with code bindings that can be generated through an API.
- Media is now available in OSDK; the demo uploads a PDF through an experimental create media reference call and displays it with four lines of code.
- Object set watchers deliver real-time updates over a WebSocket connection, so applications no longer need polling intervals.
- Runtime derived properties let aggregations and search arounds be defined in a single load objects request, replacing several network requests and manual front-end aggregation.
- Upcoming: media set thumbnails in OSDK, a library for state management with multiplayer and optimistic updates, and runtime derived properties defined in the Ontology and in Workshop.

## Outline
1. [00:05-00:42] Introductions and opening
2. [00:42-01:58] OSDK overview and the three new features
3. [01:58-05:59] Demo: media upload and real-time object set watchers in OSDK
4. [05:59-08:33] Requisitioner report and runtime derived properties
5. [08:33-10:14] What is coming next

## Transcript
### [00:05-00:42] Introductions and opening

[00:05] **Christopher Jeganathan:** Oh hey, I'm J. I work on core experience in Foundry. I'm a group lead here. It's going to be hard for me to code with this, but we'll see how this goes. Maybe I'll do the talk track this time. It'll be fun. Amazing, over to you, Landon.

[00:05] **Landon Carter:** Cool. Can we switch over to the laptop here? Laptop, there we go. Cool. All right, so today we're going to be talking about a few new features that we've been adding

### [00:42-01:58] OSDK overview and the three new features

[00:42] **Landon Carter:** to the Ontology and to the OSDK. For those that are not familiar with it, the Ontology SDK is a generated SDK that you can get in platform to write your own apps, available in TypeScript, Java and Python. We also provide code binding so you can generate your own using API. We'll be using mostly TypeScript today, and we'll be talking through a few new features. So you've seen a lot of the ways that media has been used in the platform. It's finally available in OSDK now, so we'll talk through that. You also saw how Automate is changing your data in real time, or you might be using streaming to update your data in real time, or maybe your users are just pressing buttons and submitting actions. Well, now you can get real-time updates through those via object set watchers, without having to rep [?] your dataset all the time. You just get a WebSocket connection. J will show you some more of that. And finally, we've introduced some new tools to make your Ontology experience in OSDK more fluid and more consumable through runtime derived properties. We'll talk a lot more about those later, but I think they really enhance the expressiveness that we can achieve with OSDK. With that I will turn it over to J.

### [01:58-05:59] Demo: media upload and real-time object set watchers in OSDK

[01:58] **Christopher Jeganathan:** Okay, brilliant. Will you be my mic stand?

[01:58] **Landon Carter:** Yes.

[01:58] **Christopher Jeganathan:** Ah, this is true engineering. Great, so I've got a lot of features to run through while I'm coding here. Please try and enjoy each feature equally. We're going to quickly run through the first thing we want to do in a new application, which is, I have this nice receipts application and I want to upload a PDF. This seems quite simple to do, but actually in the past it wasn't supported. So let's just shove that code straight in here. So there's a nice to-do here: drop file here. We can hit save, and then I want to just show what it would look like to use our new APIs. So, right, I have some code here that I've already put together. For you who've used OSDK before, then you're probably acquainted with how you call an action. So here I have an action where I'm uploading a file. You may have noticed that I have media that needs uploading, yet I have no media. So let's show off that new capability. We're going to get our client like we normally do in OSDK, and we're going to call experimental, not supported yet, create media reference. I promise you that name will change, but I'm showing you the bleeding edge here, so we're going to have some interesting feature names. So the first thing we're going to do is get our file. I'm going to need a file name, which brilliantly the browser is going to give me a file name, and because our media capabilities are specifically backed by an object, explicitly for the security of the data that's inside that object, I need to mention the property type I intend to use that media in. So in this case it's a PDF, and I'm not getting any errors on the screen, so hopefully that code has worked. So I'm going to go get a [?] here, drag my purchase order over. It would be awkward if this didn't work, but we're just going to wait for this file to upload, and hopefully we should see several dots here now. You may all be noticing that I've got loads of receipts coming in in real time. I'm not the only person acting in the system. I don't actually have any active friends, so these are all Automates kicking around in the background. And what I don't have is multiple network requests. I have the smallest view here that are loading these things. We're now using WebSocket, which is now a feature of OSDK that brings in all of those object sets and all of those changes in real time. So when we're talking about these systems that have automations that are running every second or more often, then I'm sure if you've used the OSDK on the front end on top of some of these applications, you've written an interval or a poll that makes it feel more real time. Those days are over. We can now celebrate the fact that we can actually make real-time systems. So I have an Automate that's filling out these fields, but I still need to be able to view these files, so let's quickly implement that feature. We go to the view invoices page, and what I have is some code that I've commented out. Please don't judge the fact that I've put an async call in on click. I'm just doing this for the demo, I swear I'm good at my job. So I've taken this PDF and I've called fetch content. We're going to await the blob and then create an object URL. Here I just need this disable to work as well, so receipt.pdf equals null. We can see that's the PDF I uploaded. We can see that my Automate has taken those fields, and if you have your magnifying glass out you can probably see that I have a purchase order on the screen. So that was four lines of code, and we've managed to start representing these things in our media sets directly in our applications, and we've managed to very quickly start uploading media, not just PDFs. We can do videos, we can do audio. You'll start to see some exciting audio and video workflows later in the day.

### [05:59-08:33] Requisitioner report and runtime derived properties

[05:59] **Christopher Jeganathan:** But I want to jump over to this requisitioner report. So this is very exciting. I have all these receipts coming in, but I want to pivot around that data. I want to find out who's spending the most money. You can see I've uploaded my receipt many times, but David Anderson, he's the real problem at this company. So the problem with this report is, to show my shame, if I just get my report, I don't know if many of you have done this before, but when you're trying to do pivots around the Ontology, you may have noticed you have to do a few network requests. I have a few load objects here. If you look at my example, we have requisitioners, and then I'm writing my aggregations manually in my front end, and then I've put some effort into concurrency and I've got some Promise.all here, but to make this report it's kind of painful. I'm going to jump into using runtime derived properties to generate this, and while I start coding, just so that my brain can function, Landon's going to run through what runtime derived properties are and what I'm doing.

[06:39] **Landon Carter:** Sure. So as J was mentioning, you can get all of this information with aggregations, or you can write some custom functions and execute those, like one function per row maybe or something like that, or you know, do all your joins in the front end. But that's not very ergonomic from a customer perspective or from a network calls perspective. So what we've done is enabled you to write those aggregations, write those search arounds directly in your load objects requests. This also allows you to have very ergonomic Ontology modeling. So for example, each of the receipts has the total amount on the receipt. You don't need to update the person that submitted that receipt to update how much they've spent in total. You just leave that information on the receipt, aggregate that at runtime, you know, in a single request. Cool, I think J is returning his data right now.

[07:54] **Christopher Jeganathan:** Yes, check me out. So this is always a nice moment, because I get to hit Command-Dot and remove all of this useless code that took me far too long to write. I've now defined my aggregations directly in my request using the withProperties feature here, and now we can look at that network tab one more time. How often do you see a network tab and go, wow? We have one call to load objects. All of those network requests are now gone. I can do these rich aggregations directly in my application as if I was writing a function natively in my front-end app. Cool, over to Landon with what's coming up.

### [08:33-10:14] What is coming next

[08:33] **Landon Carter:** Yes. Cool. So we showed these things in OSDK. So OSDK media capabilities, you may or may not know, but the media set backend will actually autogenerate thumbnails for you, for example, so we'll be adding that as something that you can grab in OSDK. For intelligent object set watchers, you still have to do a lot of your React state handling in J's demo here, which is why we didn't really show it. But at one of the sessions, if you find EA or Elliot or just come talk to J and I, we'll connect you. You can see an upcoming library that we have that will handle all of this state management for you, with easy options for multiplayer and easy options for optimistic updates when you're submitting actions from inside your own application. And then finally, runtime derived properties: in order to extend the semantic usefulness of it, we'll be exposing that directly in the Ontology as well, so you can define properties on your objects that don't require any backing data, but all of your applications will be able to get these search arounds, get these aggregations, you know, as if they were regular properties on the object. That'll also be exposed in Workshop, so that you can define, like, oh, you just need this property within Workshop. Same kind of functionality that J demonstrated earlier, you can define that in Workshop as well.

## Key facts
| Fact | Value | Time |
|---|---|---|
| OSDK languages | TypeScript, Java and Python | 00:42 |
| Media in OSDK | Newly available; experimental create media reference call | 00:42, 02:39 |
| Real-time updates | Object set watchers over a WebSocket connection | 01:19, 04:40 |
| Lines of code to display an uploaded PDF | Four | 05:19 |
| Network calls for the requisitioner report with runtime derived properties | One load objects call | 07:54 |
| Planned for media | Auto-generated thumbnails from the media set backend available in OSDK | 08:33 |
| Planned for watchers | Library for React state management with multiplayer and optimistic updates | 09:12 |
| Planned for derived properties | Defined in the Ontology without backing data, and exposed in Workshop | 09:50 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:05 | groupy | group lead | medium | Description names both speakers as Group Leads; "I'm groupy here" is a likely mishearing |
| 00:05 | land | Landon | high | Description names Landon Carter; speaker addressed as Landon |
| 00:42 | rep your data set | rep [?] your dataset | low | Intended verb unclear (possibly re-poll or re-pull); raw wording kept |
| 00:42 | jug | J | medium | Speaker is referred to as J elsewhere in the talk |
| 01:58 | mic stab | mic stand | medium | Context: asking the co-presenter to hold the microphone |
| 03:18 | medor | media | medium | Context: media property type for the PDF |
| 03:59 | get a here | get a [?] here | low | Missing word unclear; raw wording kept |
| 06:39 | onology | Ontology | high | Canonical product name |
| 06:39 | promis Alles | Promise.all | high | JavaScript API mentioned alongside concurrency |
| 07:17 | search rounds | search arounds | high | Ontology search arounds (link traversal) in load objects requests |
| 07:54 | Jag | J | medium | Same speaker is called J elsewhere; name normalized |
| 07:54 | with properties | withProperties | medium | OSDK feature name for runtime derived properties in a request |
| 08:33 | osk | OSDK | high | Context: Ontology SDK |
| 09:50 | search rounds | search arounds | high | Ontology search arounds, as above |
| 09:50 | jeg | J | medium | Same speaker is called J elsewhere; name normalized |
| 09:50 | to find that in Workshop | define that in Workshop | medium | Context: defining runtime derived properties in Workshop |
