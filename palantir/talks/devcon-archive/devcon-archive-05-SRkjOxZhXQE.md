---
event: devcon-archive
index: 5
video_id: SRkjOxZhXQE
title: "Product Launch: Rapid Software Development with OSDK 2.0"
url: https://www.youtube.com/watch?v=SRkjOxZhXQE
duration: 21:29
session_type: product-launch
speakers:
  - name: Unknown speaker 1
  - name: Iran Whitken
    role: Product manager on OSDK
  - name: EA
    role: Software architect on OSDK TypeScript
products: [OSDK, Foundry, Ontology, AIP, AIP Logic]
organizations: [SAP, MTA]
summary: The OSDK team launches the new TypeScript version of the Ontology SDK (called TypeScript 2.0 in the talk), which lets developers use Foundry as a back end from TypeScript, Python, Java or any OpenAPI-generated client. Demos show a React Native app, generic reusable libraries, WebSocket-based object subscriptions and interfaces that map different object types such as buses and planes to one vehicle shape. The talk closes with a preview of defining the Ontology in code and shipping it as a fragment through Marketplace.
keywords: [osdk, ontology sdk, typescript, type safety, react native, interfaces, subscriptions, websocket, reusable libraries, openapi, aip logic, ontology as code, marketplace]
source: palantir/raw/talks/devcon-archive/devcon-archive-05-SRkjOxZhXQE.md
corrections: 15
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: Rapid Software Development with OSDK 2.0

## TL;DR
- OSDK is the set of tools for building applications powered by Foundry, with SDKs in TypeScript, Python and Java plus an OpenAPI spec for other languages.
- The launch is a new version of the TypeScript SDK, called TypeScript 2.0 in the talk.
- The SDK is type-safe, and authentication is handled in one line of code.
- AIP Logic can be registered as a function and called from existing applications such as ERP or SAP applications through the SDK.
- Subscribe delivers changed objects over WebSocket without polling and is expected in the next version (version number unclear).
- Foundry interfaces map different property names to one shape, so one generic application can load buses and planes as vehicles.
- Ontology in code, with the SDK built and the Ontology fragment deployed through Marketplace, is announced as coming soon.

## Outline
1. [00:00-01:16] Opening and introductions
2. [01:16-05:01] What OSDK is and the TypeScript 2.0 launch
   2.1 [01:16-02:32] OSDK overview and supported languages
   2.2 [02:32-04:27] Type safety and one-line authentication
   2.3 [04:27-05:01] Not opinionated about libraries
3. [05:01-08:20] Embedding AIP in existing applications and the React Native demo
4. [08:20-10:41] Generic code and reusable libraries
5. [10:41-12:27] Subscriptions
6. [12:27-19:28] Interfaces and building generic applications
   6.1 [12:27-14:46] What interfaces are
   6.2 [14:46-16:59] Loading by interface and casting an object
   6.3 [16:59-19:28] Plane demo: mapping a new object type to the vehicle interface
7. [19:28-21:29] Ontology as code and closing

## Transcript
### [00:00-01:16] Opening and introductions

[00:00] **Unknown speaker 1:** As you've been seeing throughout the day, and hopefully been experiencing as you're doing this hacking and working on your own projects, the Ontology SDK gives you an API for your organization. It makes your organization programmable. It gives you a language that you can translate into code. This next launch is giving that language some new words and some new grammar. It's making it easier to express what you want to say, and it will be useful for doing things like building reusable components or building real-time applications and more. This is a case where we can push the frontier of what you can actually build. So I'm excited to have Iran and Eric show you more.

[00:37] **Iran Whitken:** Hello. Hello. Thanks for having us. So my name is Iran Whitken. I've been with Palantir for about eight years. Five years I've worked with companies like yourselves, helping you adopt Foundry. In the last three years I've been a product manager, leading the product development of OSDK.

[00:37] **EA:** And I'm EA, is what the people call me around here, and I'm a software architect on OSDK TypeScript. I've been a palier [?] for 17 years and on the OSDK for a year.

### [01:16-05:01] What OSDK is and the TypeScript 2.0 launch

[01:16] **Iran Whitken:** So you've probably heard a lot of OSDK verbs here in the last few hours, and tomorrow we're going to hear a little bit more. I hope I'm turning around in your build sessions and I'm seeing people using it. What is it? It's the word that we use to describe the set of tools that are given to a developer when they want to build their application powered by Foundry. So imagine it doesn't matter if you're writing your React application or you're writing your Python application outside of Foundry, but you still want to use Foundry as your back end, Foundry as your infrastructure. OSDK is the connecting tissue to do that, and we are doing this through an SDK that is written in TypeScript, in Python and in Java, and we also publish an OpenAPI spec. So if you want to take that spec and load it into one of the open source generators, you can do this in C or in Go or whatever favorite language that you want. And we started that journey about two or two and a half years ago or something like that. Since then we've discovered that we can do the language even better. What we're now launching is what we call TypeScript 2.0, which is a new version of the TypeScript SDK, and that's what EA and I are going to show you. Actually, it's on me to press these buttons.

[02:32] **Iran Whitken:** So, what can we do with OSDK? The first thing is we want to build tools that are fun to work with. In this example, I'm showing you a TypeScript application. You can build React Native applications running on iPhone, on Android or what have you. You can build AngularJS. I'm not saying it's fun, but sometimes you have to do that. And as I said, you can use OpenAPI and do whatever you want with that spec. We want to make sure that whatever we are providing helps you write a type-safe application. If you don't know what that means, it means that it's not that you're not going to have bugs, but you're going to catch the bugs in your development stage and not in your production stage, because it's all going to be type-safe. We're going to tell you exactly what properties you can use from the Ontology, how you can use them, and all of that. We're going to simplify the whole process of the OAuth flow into one line of code, and you're going to see that line of code, and the whole redirect and everything is going to be managed for you. We want to keep it simple. I'll let you do the last S as you please. But this is all the code that you need in order to instantiate a client, create an authentication object and use this object to query something from your Ontology. So pretty simple. I'm not saying that this is the best app or the most productive app, but it just shows you how simple that app could be.

[04:27] **Iran Whitken:** We're also making sure that we're not too opinionated, in the sense that what the SDK lets you do is the connection between your application and Foundry, but what you do in your application is pretty much up to you. So in this example, we're showing you how you can use SWR as your state and query library, but you can use React Query or whatever other library that you want. You can also build your own libraries in it.

### [05:01-08:20] Embedding AIP in existing applications and the React Native demo

[05:01] **Iran Whitken:** EA is going to present some of this in a minute. Last thing, one of the things that I really like about OSDK is the ability to take all the AIP functionality that you have in Foundry and embed it in existing applications. So it's not just, hey, I'm going to start a new project from scratch and now I'm going to build the whole UI. Imagine any of your ERP applications, any of your SAP applications, whatever you have. You can now take an AIP Logic, register it as a function, use the SDK to use that function and just call it from wherever you are in your organization, calling into Foundry. In this example, and if you've seen this in the booth in the dining hall, imagine this as an existing application, and I'm using the SDK to query an AIP agent and ask questions about chess or about my Ontology. So just as an example here. Let's go to a quick demo. If we can switch to the demo machine on one.

[05:42] **Iran Whitken:** So this is my VS Code. In this one I'm using an Ontology that is querying a Wi-Fi location data set that I took from open-source places. I'm just presenting this as a way to show how we're using the SDK. All that you need to do is basically query that specific object that you want with your client, and define the where clause that you want. I'm filtering here based on Manhattan borough. I'm selecting whatever properties that I want, so I can trim down the Ontology just to the properties that I want from that specific object, and returning the first page of 50. And just to prove to you that this runs on a native app, I'm just going to run an iOS simulator and launch that app in a second. It will show you the Expo framework. And that failed. That's great. So, we can't have something without a bug. Okay. So here we have the Wi-Fi locations listed here. If I want to show them on a map, I can also show them on a map. So very simple. I can also use any of the functionality of what we saw previously on the platform SDK. I'm not going to do the whole create a data set, run a build and all that, but I can run the admin APIs. So in this case I'm just calling the admin API to see who is the logged-in user, and I see that it is myself. Basically, you see the data from Foundry either as platform APIs or as SDK. So with this I'm going to hand over to EA. Number two please.

### [08:20-10:41] Generic code and reusable libraries

[08:20] **EA:** Awesome. This is cool. I can't believe I have to go to the other one, because that was really cool that we just saw seconds ago. I feel bad that we're not that cool. We're going to open up the buses in New York if the data is still there. Well, that's cool. Or not. Oh, there they go. Okay. So I'm loading the data from the MTA in New York. It's not very exciting to do, but hey, there's a cool map and it's 3D. But where I'm loading this from is a generic piece of code. So I've created this data source for, what's it called? CM [?] is the library that does the map. This data source knows nothing about my own Ontology. This is a generic library that's not like the one that we made. None of these things are my Ontology. And so I can use the generic types that came from the OSDK to build something that knows nothing of the Ontology and yet can load your objects up and pass them back to you in a type-safe way that you know is correct. In this particular case, we're loading up objects like you would do for any other Ontology thing, but instead of getting back the concrete type, we're getting the generic. This is really cool then, because if I go back to my app here and I want to change this around, I could just change the object I'm passing in and the mapping of the fields, and I didn't have to do any of that extra work. Whereas otherwise, I have to make a new data source. I have to load all the objects again. And so you can start to build things for yourself or for others that make these things reusable. This means I could take this library version that you had and publish that on GitHub. I don't have to necessarily have it be something that lives only on my instance, because it's not specific to mine. It's just a mapping library that works on any objects. And in fact, I did that. On my personal GitHub, I have a bunch of different things that you can use that are all based on the same concept that I built for doing the demo. You want to get a bunch of OSDK pages that are cached in SWR, that do server-side sorting or anything you want, where clauses like that. Instead of doing that much code before, now you can do this much code and you don't have to write that ever again if you just always want to load those pages up. And so as you start to get your patterns in what you do where you work, you can actually build up your own library of things that save you a ton of time.

### [10:41-12:27] Subscriptions

[10:41] **EA:** Cool. So next I'm going to show you subscribe, which I don't think is all that cool besides the fact that it works, but there's really nothing to it. So I'm going to go ahead and turn off the full load of this data. I'm going to say this now before I show you the code, because the MTA data is so slow at updating that you might be upset. Okay, so let's go look at subscribe. This is actually all you would expect it to be. There's literally nothing you have to do. You say subscribe, you get on-change calls, you get the objects, the SDK objects. That's it. Hopefully, so

[11:19] **Iran Whitken:** just to cut you off here. So before, I had these five lines of code that you're saying. What I actually had to do is put a timer that every five seconds or what have you does a refresh on the server, gets all the data set back, and then manages the changes between the thousand objects that I had on the client and the two that were just updated. So now, instead of doing all of that complexity, I don't need to do this. I can just subscribe and get the two objects that were updated and then decide what I want to do with them in the application.

[11:55] **EA:** Exactly. And this is over WebSocket, so we're not polling. There's no additional work here. We're just sitting here waiting for the server to tell us, and the objects change color to sort of show you how old they are. But it's really simple this way.

[11:55] **Iran Whitken:** That's cool.

[11:55] **EA:** As you saw, I didn't even load anything to begin with. We're just getting the objects as they change. So that's subscriptions. It's pretty cool. It's coming in the next version. I think in 21 [?]. I hope it comes in 21 [?].

### [12:27-19:28] Interfaces and building generic applications

[12:27] **EA:** Now I want to show you other ways that you can reuse your code, and for that I'm going to talk about interfaces. Interfaces are a Foundry concept that are not that different from interfaces in other programming languages. You can define sort of a virtual object and put properties on it, and then you can make various Ontology objects implement it. What this lets you do then is write your code for just that interface. As people apply that interface to new objects in the Ontology, they'll just kind of start showing up and be available to you. Or you can use it for other things. So I made one earlier. It's called vehicle. It's got the exact same properties. There's only two here, versus the MTA object had like five, but I only need two. So we have this vehicle, and when I save this and do the full subscribe, it's going to be pretty uneventful because, well, I didn't change anything, right? It's just using the interface now. So I kind of want to talk about what interfaces are a little bit, how you can use them to your advantage and how they work, and then we'll come back to this. So if we go

[13:44] **Iran Whitken:** Yeah, I just want to pause here for a second. Yeah. So on one end we talked about type safety. So we have a very typed system where we're saying, hey, read these Wi-Fi locations or whatever, MTA bus locations and all of that. On the other end we want to make it generic. So we want to load to the map not just buses, we want to load buses and taxis and whatever. So how do you get all of these things to work together? By defining an interface that all of these objects implement, and then use this interface within our language. So you get the type safety from the interface, but for all the objects. Imagine your database had interfaces and you could load any table from your database without knowing in advance what the table name is, as long as you know that it always has these three columns or something like that.

[14:21] **EA:** Yeah. And actually cooler than an interface, you know, like if you have an interface in Java and my interface has getName and his interface has getName, we have this problem where, well, which getName are you using? Hopefully they both return string and you don't have a problem. With interfaces in Foundry, they're actually mapped. So the property names don't have to be the same. You're saying, to implement this interface, these properties map to this type. And so you can have reuse of names. You can implement multiple interfaces that have the same names on them, and you have no problem with that in terms of what you're designing. So you don't have to change your code as you get new object types. So let's go, oh, it's here. We'll look at that real quick. So here I'm just loading an object. We're not doing the generic coding anymore. I'm just strictly downloading an object, and it's an MTA bus. And to go back here, I can load this by vehicle. I'm just showing you the first one. I'm just getting the first one out and showing it to you in this lovely interface. So we'll save this here, and when I load by the vehicle, it's not going to waste time loading other properties I don't care about. You don't need that. You're saying, I want the vehicle. There's also some other metadata on the object, like, hey, this is in the context of a vehicle versus it being an MTA bus. And in fact, we can take an MTA bus and we can tell it to act as a vehicle and use its own mapping. As I do this, hopefully, oops, I should have done load the object first. Here, let's do this. Load the object, and then I can tell it to, so that API name is MTA bus and the object type is MTA bus. But as I cast it, I guess, as a vehicle, it changes to be that shape.

[16:21] **Iran Whitken:** Why this is cool? Because there are a lot of cases where you need the specific objects. You want to have a form. You need to fill all the properties of the form. But that specific object needs to also load to something that is generic. So you build a generic map. The generic map doesn't care whether you're presenting a bus or you're presenting a taxi or representing something else. So you can build this thing and say, hey map, take this as a vehicle and take the other thing as a vehicle and present them on the map, while the other part of your application knows more about the specifics of the object. So you can decide how you play with both of these sides.

[16:59] **EA:** Yeah. So let's go. I have this plane. There's just one plane in my data set. I'm sorry. But let's have it implement this. First I'm going to show you in the properties. I don't know if I can do this quickly. The location is called location, right? It's not called whatever we had over here, current location, right? And same, there's no last updated field on this thing. Oh, I lost my, sorry, one second. Okay, so back to my plane. So let's have it implement this interface. So we go ahead and find it. Maybe vehicle. It needs to have these two properties. What I'm going to do now is say, hey, current location actually maps to location on this object, and last updated actually maps to, let's say, time position on this object. Go and do that, and we're going to save it. And now we come back to this demo over here, and my plane updates like every second. So we're going to use that to our advantage to make sure that it loads. I'm going to tell it I want to load vehicles, but only ones that have been updated in the last 100 seconds. And hopefully, if everything goes according to plan, that updated. And we have an object type of plane. It's a vehicle, but it's a current location, and the last updated is not whatever was on that object. So you can use these interfaces to migrate data to new object types. You can use it to support planes and buses on your map. You can do it for all kinds of various things. It's really, really powerful. It's going to help make it so that you can build a generic application without even knowing necessarily what the end objects are going to be. And I think it's worth noting here that this SDK I've generated doesn't know about planes. This object isn't in here. This just knows about vehicles. At runtime, as it goes, it loads the mapping. It figures all of this out and gives you the correct data. Guessing vehicle here is meaningless. Okay. So we can finish that all out. Now that this is a vehicle, we can go back to our map, and it did vehicle. So there's my one airplane. It's down there in, that's not very exciting as a demo because there's only one. I'm really sorry. My other airplanes are gone. But it shows you that we didn't update this application at all. We coded it for vehicles. We had the ability to use current location and location, and we don't have to do anything else.

### [19:28-21:29] Ontology as code and closing

[19:28] **Iran Whitken:** Yeah. So let me challenge you. I want to build an application, like I'm a third-party provider. I build an application and I want to adopt that application to various customers of mine. How would I code that into my application?

[20:00] **EA:** I don't know if exactly, but ontologies code [?] you want to do. Oh, I see you're queuing code [?]. Okay. Yeah, why don't we switch to the slides and we'll do ontologies code [?] real quick. Cool. So the other thing that's coming soon, this is a slide because I can't actually run it for you right now, is we're actually going to start shifting this to be more developer first. If any of you have done your projects today and you didn't already have data, you found how annoying it is to create your Ontology objects to make an application that doesn't have any backing data. It's pretty annoying. But here we're going to shift to a world where, hey, you're doing a dev-first project. You can make your Ontology in code, define it, have it built as part of your build process, make your SDK as part of that build process, and then even later deploy that Ontology fragment into a stack using Marketplace, so that you could say, hey, build this one application and have it work somewhere else with that Ontology fragment. When you couple this with interfaces, now things get really powerful. I can ship an app that only knows about vehicles that renders a map like this, and it goes to your stack and you install it. You just make any object implement vehicle and they're going to show up on this map, right? I don't have to know anything else about your objects. So it's really going to start making it possible for us to build products on top of Foundry. I think right now people can build applications pretty well. This will really start opening up the ability to just code and make a

## Key facts
| Fact | Value | Time |
|---|---|---|
| Languages with an OSDK | TypeScript, Python, Java, plus an OpenAPI spec | 01:54 |
| Time since OSDK journey began | about two to two and a half years | 01:54 |
| Authentication flow | OAuth flow reduced to one line of code | 03:49 |
| Page size in demo query | first page of 50 | 06:22 |
| Subscription delivery | WebSocket, no polling | 11:55 |
| Subscribe availability | next version, "21" (unclear) | 12:10 |
| Interface property mapping | property names need not match between objects and interface | 14:46 |
| Plane demo filter | vehicles updated in the last 100 seconds | 17:37 |
| Coming soon | Ontology defined in code, deployed as a fragment with Marketplace | 20:39 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:37 | Palunteer | Palantir | high | Company name misrecognized |
| 00:37, 01:16 | OSTK | OSDK | high | Product name; title and rest of talk use OSDK |
| 01:54, 02:32 | OCDK | OSDK | high | Product name misrecognized |
| 00:37 | palier | palier [?] | low | Probably "Palantirian"; not certain, raw kept |
| 03:08 | typely saved | type-safe | medium | Context is about type safety |
| 03:08 | OAS flow | OAuth flow | medium | Context is authentication with one line of code and a redirect |
| 05:01 | AAP agent | AIP agent | high | Palantir product name AIP |
| 05:01, 05:42 | myontology / my Ontology | my Ontology | high | Joined words; casing per canonical Ontology |
| 06:22 | Manhattan borrow | Manhattan borough | high | NYC context |
| 06:22, 10:03 | wear clause | where clause | high | Query filter term |
| 08:20 | myon ontology | my own Ontology | high | Context: generic library that knows nothing of my own Ontology |
| 08:20 | CM | CM [?] | low | Name of the map library unclear, raw kept |
| 11:55 | 21 | 21 [?] | low | Version number unclear (possibly 2.1), raw kept |
| 13:44 | taxes | taxis | high | Contrasted with buses; taxi used later |
| 20:00 | ontologies code / queuing code | ontologies code [?] / queuing code [?] | low | Probably ontology as code, but unclear, raw kept |
