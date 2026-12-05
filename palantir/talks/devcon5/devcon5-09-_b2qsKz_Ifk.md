---
event: devcon5
index: 9
video_id: _b2qsKz_Ifk
title: "Deep Dive: Advanced Ontology | DevCon 5"
url: https://www.youtube.com/watch?v=_b2qsKz_Ifk
duration: 24:39
session_type: deep-dive
speakers:
  - name: Landon Carter
    role: group lead working on the Ontology
products: [Ontology, Foundry, AIP, Gotham, Pipeline Builder, AIP Logic, Workshop, OSDK, Object Security Policies]
organizations: [Palantir]
summary: Landon Carter walks through advanced Ontology features and four Ontology design principles borrowed from software engineering: domain-driven design, Don't Repeat Yourself, Open-Closed, and Producer Extends, Consumer Super. He covers interfaces (including multi-inheritance), structs with reducers and struct main fields, derived properties, security layering up to sub-cell security and entity resolution, and object-backed link types, tying each feature back to the principles. The talk argues the Ontology is effectively the software powering an organization and that its depth is battle-tested from Gotham through Foundry and AIP.
keywords: [ontology, design principles, domain-driven design, interfaces, multi-inheritance, structs, reducers, struct main fields, derived properties, object security policies, entity resolution, object-backed link types, gotham, agents]
source: palantir/raw/talks/devcon5/transcripts/devcon5-09-_b2qsKz_Ifk.md
corrections: 7
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Deep Dive: Advanced Ontology | DevCon 5

## TL;DR
- The Ontology journey is described in three steps: golden tables (data integration), operational decision-making (actions, logic, functions, models), and AI-first (LLMs and automation).
- Four Ontology design principles are the core takeaway: domain-driven design, Don't Repeat Yourself (Rule of Three), Open-Closed, and Producer Extends, Consumer Super (PECS). The Ontology is described as effectively the software powering an organization.
- Interfaces let one workflow work across several object types; the Foundry Ontology supports multi-inheritance and multi-level interfaces.
- Structs group related fields and metadata in one property; reducers and struct main fields let a struct surface a single most-relevant value.
- Derived properties keep data normalized while defining business logic for inferred values.
- Security layers range from dataset-backed, to row-wise, cell-level and sub-cell security, with entity resolution possible via derived properties; object-backed link types expose or hide an intermediate object.

## Outline
1. [00:00-04:03] Introduction and Ontology journey
   1.1 [00:46-01:44] Golden tables, operational decision-making, AI-first
   1.2 [01:44-03:04] Gotham history and battle-tested depth
2. [03:04-07:26] Four Ontology design principles
3. [07:26-11:38] Interfaces
   3.1 [07:26-09:00] Interface-powered workflows and multi-inheritance
   3.2 [08:54-11:25] Tying interfaces to the principles
4. [11:25-12:32] Producer Extends, Consumer Super with interfaces and OSDK
5. [12:32-17:50] Structs, reducers and struct main fields
   5.1 [12:32-13:47] Gotham address struct and Foundry equivalent
   5.2 [13:47-14:59] Structs for LLM output (Slack helper bot example)
   5.3 [14:59-17:12] Reducers and struct main fields
   5.4 [17:12-17:50] Structs and the principles
6. [17:50-19:33] Derived properties
7. [19:33-22:55] Layered security and entity resolution
8. [22:55-24:33] Object-backed link types
9. [24:22-24:39] Conclusion

## Transcript

### [00:00-04:03] Introduction and Ontology journey

[00:05] **Landon Carter:** Hi, everyone. Thanks for coming. I'm Landon. I'm a group lead, and I work on the Ontology here at Palantir. Hopefully you've heard of it. Today, we're going to be talking about some advanced Ontology features, but really we're going to be talking about mastering the underlying primitives. We've been adding a lot of new features to the Ontology lately. Some you may be aware of and have seen at DevCon launches, some you might not have seen yet. You also might not understand the intention behind these features or quite how they all fit together. This session is going to walk through the features, why we've built them, and how we are putting them together. This is going to be a deep look at some of our problem-solving, showing how we're turning problems into products.

[00:46] **Landon Carter:** Let's talk a little bit about the journey of the Ontology. We started with golden tables. This is about getting your data integrations right: pulling all of your data from disparate sources, collecting it in one place, making it easy to use, and eventually getting it into the Ontology. Next, we step to operational decision-making. This is about capturing the kinetics of your organization through things like actions, logic, functions, etc., and integrating all of the models as well. It's about taking data into the system, doing compute inside the system, making those operational decisions, and then getting it out of the system into the real world where it can have real effects. Finally, we move to AI-first. Now we're starting to integrate LLMs into the system. We're starting to layer on automation that is going to be mechanizing all of those kinetics that you've already captured in your actions, functions, etc.

[01:44] **Landon Carter:** Before we dive into the features, I also want to take a look back in history towards Gotham, which was Palantir's original product. Gotham is used to power all of our intel and defense applications. Still is. We have a long history of developing the Gotham product. In the past, a lot of the intelligence workflows made very heavy use of unstructured data. You can think about reports coming in, PDFs, documents, etc., and analysts sitting, toiling for hours, trying to extract that data out of them. Gotham was built to help them ontologize that data, help them capture that value. My point here is that we've been at this for a long time, and we're very good at helping you capture those nuggets of information out of your unstructured data. With the advent of AI-first workflows, LLMs themselves are very good at capturing this unstructured data.

[02:42] **Landon Carter:** Overall, the Ontology that we've built out through Gotham, and now through Foundry and then AIP, has been battle-tested and has a huge amount of depth of features, as you've seen throughout this presentation and in prior DevCons. We don't really think that any AI lab is going to magic an ontology into existence that's as deep, well-built, or battle-tested as this one.

### [03:04-07:26] Four Ontology design principles

[03:05] **Landon Carter:** As we go into the features, I'm going to be hitting on these four Ontology design principles, and this is really the crux of what I want you to take away from this presentation. These Ontology design principles are lessons that we've learned from the field over many years of tradecraft. These are the things that our forward-deployed engineers are using and thinking about when they are helping you design your ontologies. We've broken this down into four principles for this presentation.

[03:31] **Landon Carter:** First and most importantly, we have domain-driven design. This is about capturing the semantic intent of your data. This is about the fact that most of your real-world objects should be represented one-to-one in the virtual twin that is your ontology. This is not a virtual twin of your data sets into the ontology. This is a virtual twin of what really exists out in the world. By structuring your data and your ontology to capture all of this semantic information, with objects [transcript gap], you're going to find it much more intuitive to use, and also your agents are going to find it much more intuitive to use.

[04:11] **Landon Carter:** Next we have "Don't Repeat Yourself," using the Rule of Three, which is to say: if you've built the same thing three times, you should probably try to refactor and capture that common workflow or that common data. Again, this is going to help both you to navigate your ontology and your agents to navigate your ontology. This is going to help a lot with context management, rather than having to sift through 12 object types that all look more or less identical, but maybe are used for slightly different niches of data or by slightly different teams at your organization. If you capture all of that into one object type or into interfaces, as we'll see later, you can avoid repetition and it'll be much easier for you to manage and figure out what is the canonical representation of this data, what is the canonical workflow. Again, this will help your agents with context management.

[05:02] **Landon Carter:** These next two are going to borrow some language from Java. I'm a Java developer, so bear with me for a second here. We have "Open for extension, and Closed for modification," typically shortened to "Open-Closed." What this means is that you are capturing the nuggets of your workflow in a way that you've locked away the most critical, core pieces. That's closed for modification. No one's going to accidentally break your core workflows. At the same time, you want that to be open for extension so that other developers in your enterprise can build off of your core data model. They're going to extend it with new workflows, with new types of data that fit into common interfaces, as we'll cover later.

[05:46] **Landon Carter:** Next, we have "Producer Extends, Consumer Super" (PECS), also known as covariance and contravariance. Again, this is a bit of a Java term, so bear with me. Basically, what that means is that you can have a plug-and-play ontology, which is to say, if you've designed things on interfaces, you can extend them and you can consume from things, you can use superclasses to consume them as well. You'll also see a couple of books down here that I would recommend on the topic overall.

[06:18] **Landon Carter:** For all of the software developers, what you're probably realizing is that these four ontology design principles that I've just laid out are, in fact, software design principles. This is really one of the key insights you should take away. The Ontology is effectively the software that's powering your organization. Because of this, we can borrow lessons from the long history of programming language research and software engineering research. I've read some really exciting papers about it, and those are the types of open source projects and places where we see this, not just in Palantir's ontology but elsewhere in the world, and we can draw lessons from all of this open-source intelligence, everything else that people have been trying.

[07:00] **Landon Carter:** In summary, over the time and battle testing of all of our various deployments, all of our various enterprises across government, across commercial, across lots of different regions of the world, these are the four principles that I wanted to focus on today. As I said, they've proven themselves over time, they've been battle-tested, and they're the principles that we've found the most success with when designing the most functional ontologies in the world.

### [07:26-11:25] Interfaces

[07:26] **Landon Carter:** I wanted to start with interfaces, which we've talked about at a couple of previous DevCons. The idea of interfaces is that you can have interface-powered workflows that then work off of any of the object types that implement those interfaces, either all together or one at a time. In this example, we've got an interface-powered workflow that's going to be built on the building interface, and you can see that we've got restaurant [transcript gap] as three different object types that implement the building interface. Either we can apply our workflow across all three of them at once, or we can have a picker, maybe when we go into this workflow, where "Oh, I'm going to be looking at restaurants today," and I don't need to build three copies of the same app for each of these three workflows, or each of these three data environments.

[08:15] **Landon Carter:** You can also see, over on the right, that arena also extends schedulable resource. This is important. The Foundry Ontology is multi-inheritance, so you can use the arena in both workflows built around buildings or workflows built around schedulable resources. Say that you're trying to schedule a game: you might need to schedule some events as well as a building, and you can use the arena for both of those. Not really shown here, but I also wanted to highlight that interfaces are multi-level, so you can have interfaces that extend other interfaces for more complex workflows.

[08:54] **Landon Carter:** Let's tie that back to our ontology design principles. First and most importantly, we have domain-driven design. Interfaces are going to let you think abstractly without hyperfixating on any specific data set quirks that you might have. One of the worst patterns that I see, not to call out anyone that's done this before, is to go through Pipeline Builder and just click "Next, Next, Next," "Ontologize," and click "Map all of my properties." That's going to result in you effectively just copying whatever your upstream data set is, which is fine as a starting point, great as a starting point, but it doesn't give you the time to step back from the problem and think through your workflows from first principles. Overall, the goal is that with a well-designed ontology, using it should feel very intuitive. You should be able to enter a flow state when you're trying to work with it, as well as your agents. You should have API names that make sense, you should have links that make sense. The more that your ontology represents what you're actually dealing with in the real world, the more flexible and scalable you'll find it to be.

[10:02] **Landon Carter:** Next, interfaces help you not repeat yourself. I've talked about how this buildings interface lets us build a buildings Workshop, and then that can be used for our three different object types. So, interfaces make it much easier to avoid workflow duplication.

[10:19] **Landon Carter:** Next, open for extension and closed for modification. You can imagine that this building interface is something that's core to our enterprise. It's been battle-tested, it's been refined over time. We figured out what the critical properties are here, what the critical links are that it might have. We want to lock those down, so we're going to close that interface for modification so that no one accidentally messes it up, while still leaving it open for extension. So, other builders in your organization can extend it with new workflows, new object types, etc.

[10:54] **Landon Carter:** Because the Ontology is multi-inheritance, you also can favor composition over inheritance. Again, this is a really common software debate, composition versus inheritance. For our example of the sports arena, you can see that it extended both building and schedulable independently, effectively composing those two topics rather than trying to inherit this weird schedulable building object or interface that you might have otherwise.

### [11:25-12:32] Producer Extends, Consumer Super with interfaces and OSDK

[11:25] **Landon Carter:** Finally, we have Producer Extends, Consumer Super (PECS), again called covariance and contravariance. If you go look that up on Wikipedia, you'll find that this is a pretty common programming language term. Effectively, what this means is that you have flexibility when you use interfaces. So, if you've built an OSDK [transcript gap]

[11:55] **Landon Carter:** On the other side of that, for super, this is a bit of Java terminology, but if you're trying to call a function on DevCon keynote, which is to say consume a DevCon keynote object, you can safely call reschedule DevCon keynote, or you can call a function whose signature is reschedule with a question mark super Event. You can call it because DevCon keynote has a superclass of Event. Again, Java terminology, if that doesn't make sense, that's fine. Basically, what this means is that interfaces give you flexibility with your workflows and flexibility with your functions.

### [12:32-17:50] Structs, reducers and struct main fields

[12:32] **Landon Carter:** Next, I want to talk about structs. This is a pretty old UI, and I basically just wanted to hammer home again that we've been at this for a long time. This is our original Gotham Palantir Dynamic Ontology Manager, P-DOM, and this is the address struct property that we have there. This is how the address struct shows up in the Gotham front end. You can see that the address is made up of multiple fields even though it's a single property. We have Nørregade 42, which is the street address. We have Copenhagen, which is the city. These are two different fields on our struct. We're also capturing metadata. Under the Sources, you can see that this is Manually Entered Data as opposed to coming from one of our upstream data sources. You can see who created it, when it was created, when it was last modified, etc. All of this is metadata that we've captured directly alongside the property value as effectively additional struct fields.

[13:26] **Landon Carter:** How does this show up in Foundry? You see something very similar now. You can define a struct property. In this case, we have our same address on our Office Building example. You can see that the address has a Street Address, City, State, and Postal Code. This also shows up in Actions, where you get a fancy little drop-down that indicates that these are grouped together.

[13:47] **Landon Carter:** We've also found that structs are very useful in the advent of LLMs. As Colton was showing in his demo earlier, AIP Logic does capture some of the reasoning for you behind the scenes, but sometimes it's really useful to ontologize that for further processing. This is a real-world example of a Slack helper bot that we've set up on one of our help-ontology channels where people ask questions. You can see that out of this AIP Logic, we're capturing both the response that we want to pass along to the user, and some metadata like the most relevant Slack message if this question has been asked before, and the most relevant doc URL. This is linked to our public docs page. We also capture the reasoning that the LLM had behind its answer. We can use that for downstream processing.

[14:36] **Landon Carter:** If I actually go run this example, I ask, "How do I make a new object type?" It gives me a response, and I'm capturing, again, the response and the most relevant Slack message. It didn't need one because this is a very straightforward question. We're capturing the most relevant doc URL, which is probably our page about object types, and we're also capturing the reasoning if we wanted to look at that later as well.

[14:59] **Landon Carter:** Now, you might be asking: this metadata goes against some of our ontology design principles, where we really want to focus on semantically relevant information. That metadata is relevant, but it's not semantic. To bridge this gap, we're going to introduce two new features: reducers and struct main fields.

[15:20] **Landon Carter:** One of the most powerful features of Gotham is that every property can have multiple values. They could be coming from different data sources, could have different security [transcript gap].

[15:53] **Landon Carter:** What we're doing with reducers is pulling from that list of different addresses. In this case, we've said we're going to pull the most recent: the struct which has the most recent last-modified-on metadata property, and bubble that one to the top. In many of our UIs, you'll see just that one address. That's the one that you want to focus on. If you hover on it, or in some UIs there's an expand or a show more type of button, you'll see the rest of the addresses. You can search across all of them, but when you don't need to think about the full history, you just get to look at the single one.

[16:32] **Landon Carter:** A similar concept applies for struct main fields. In this case, we've got a geolocation, and the main field is just going to be that single geopoint property. But we also want to capture metadata like when it was created, who created it, and so on. What we've defined here is the value, which is the geopoint property, as the only struct main field. So, even though it's a struct, we can use this property as if it was just a geopoint. We can use it in all of our geopoint workflows. It will show up as just a geopoint in the UI, and again, on hover, or if you need to, you can look through the additional metadata fields to see that additional information.

[17:12] **Landon Carter:** Bringing this back to our ontology design principles: how do structs, reducers, and struct main fields fit into those? First, we have domain-driven design. Objects should represent semantically meaningful concepts, and this is perfect to do with structs. You don't have to separate each of the fields of the struct into different properties. This is a more semantic way to capture that data. And again, Don't Repeat Yourself: structs can also help capture the most important metadata in the most proximate location, which is associated with the rest of those properties. Otherwise, you might have to pile those metadata fields onto a sidecar object or onto some other hidden properties.

### [17:50-19:33] Derived properties

[17:50] **Landon Carter:** Next I want to talk about derived properties. This is a very powerful feature. In this example, we've got basically an org chart. We've got my object up there: Landon Carter, group lead, Team Ontology. But we want to add some additional fields. "Peeps" is basically our internal term for people that report to me. Let's say, in this example, I have three peeps, and their peep names are 1, 2, and 3. I could capture that data by adding additional properties to the worker object to just write them there. That would be called denormalizing the data. I'm copying it around so that it's very useful to use in place. However, that can make the data very brittle. If one of my peeps decides to update their name, or if I get a new peep, that data is already represented in the rest of the Ontology through the links and the linked objects. With derived properties, I can leave my data in a normalized format, which is to say, I leave all of the data where it normally would live, and I can define the semantic business logic around how I would infer those property values. In this case, for my peep names, I'm going to search around to my peep objects, and then collect a list of the worker name property, so that's the names of all of my peeps. For the peep count, I'm just going to count the number of linked worker objects where I have a lead peep relationship with them. So, we're defining the business logic in our Ontology to capture that in a very useful and productive way.

[19:15] **Landon Carter:** Again, hammering home our ontology design principles, this is capturing domain-driven design. Derived properties make it much easier to avoid data duplication and represent your objects in a semantic way, without having to deal with the brittleness of denormalizing your data.

### [19:33-22:55] Layered security and entity resolution

[19:33] **Landon Carter:** This last section I'm going to fly through. This is a lot of very complicated ways to combine all of the features that we've talked about so far, as well as a few additional ones. What I really want you to take home from this is the depth that you can reach with the Ontology when you layer all of these features together. You don't really need to understand these examples. I'm just trying to show you the depth that you can achieve.

[19:57] **Landon Carter:** One of the more powerful features of Gotham, as I said, is that properties can have multiple values at different security levels. Let's talk about where you might want that in Foundry. We're now skipping to a different example: patients and data about them. We've got a few patients here, and at our level zero of security, we've just got dataset-backed security. All of these have the same security applied to them. With row-wise security, which you can achieve through restricted views, or with Object Security Policies that Kevin and Laura were launching earlier, you can now say this row is secret. Alex Karp is a VIP. Not everyone at the hospital needs to know that he's there. You also see some additional information that might need to be restricted.

[20:43] **Landon Carter:** You can step this up into cell-level security by combining row-wise security and column-wise security, which again is what Kevin and Laura were talking about earlier. With OSPs, this is very easy. You could also achieve this in the past with restricted views plus multi-dataset objects, MDOs. Now you can see that the patient note section has different security for different objects, and that it has a different security from other columns in our dataset.

[21:08] **Landon Carter:** You can step this up a level further with derived properties to achieve sub-cell security. In this case, we've split the array of patient notes so that each element of the array has its own unique security level. You can see that some of our more sensitive patient notes, like this one, where the patient suspects the spouse is poisoning him, can be locked away with a more secret marking applied to it.

[21:30] **Landon Carter:** Then you can go a level further. Gotham has a really powerful tool called entity resolution, where if you notice in your data that I actually have two objects, and I realize this was a data integration error, or I've just learned some new things, I want to resolve them to be a single object. You can do that as well. In this case, we have a Diana Mercer and we have a Diane Mercer. We've realized this is actually just a single person, and we should resolve them together. With derived properties, if you link it up in just the right ways, you can achieve this entity resolution concept, so that when you open up either the Diana Mercer object or the Diane Mercer object, you see properties from both, and they carry with them their individual original securities.

[22:12] **Landon Carter:** This is a very complex data model. You don't need to understand it, but this is how that works under the hood. We've got two layers of objects, which in this example are equipment and then equipment observations. You can see a bunch of links between them about what's been resolved to what, and you can see a three-step chain on the derived properties for how to ensure that whether you're looking at Equipment A or Equipment B, you see the same data in either case. If you were to resolve in a third, Equipment C, you would see that it immediately updates with all of the data from all three equipments.

[22:45] **Landon Carter:** On levels of security, again, the ontology design principles empower you to do domain-driven design. You're expressing your security in a semantically precise way, especially with Object Security Policies, as you saw from Kevin and Laura's demo earlier. You could see that directly in the Ontology, you have security policies with names that make sense and which protect specific properties or specific rows of your data.

### [23:08-24:22] Object-backed link types

[23:08] **Landon Carter:** Finally, I'd like to introduce object-backed link types. It's another one of our more complex features. Returning to our org chart example, we have employees, and we have ventures, which is the team that they're working on, and we also have a venture staffing, which connects them. This venture staffing object captures some metadata about when the employee worked on a particular venture. This is a kind of special case because sometimes, in some workflows, you don't really care about the venture staffing. You just want to see what all of the teams are that this person has ever worked on. For that, you want to take a link directly from the employee to the venture. With object-backed link types, you can implement that link with the venture staffing object. On the other hand, in some workflows, you do want to step through the venture staffing object and filter based on those properties. For example, if you want to find the current venture, that's the process that you would use to do that.

[23:59] **Landon Carter:** How do object-backed links fit into our ontology design principles? Once again, domain-driven design, our most important principle. Objects should represent semantically meaningful concepts, and the links between them should represent semantically meaningful concepts. Sometimes, the venture staffing is semantically meaningful. Sometimes, it's just a helper object, and it needs to be hidden. With object-backed link types, you can achieve both.

### [24:22-24:39] Conclusion

[24:22] **Landon Carter:** All right, I'd like to conclude by hammering, again, our four ontology design principles: domain-driven design, Don't Repeat Yourself, Open-Closed, and Producer Extends, Consumer Super. With that, I will close it out and take any questions. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Ontology journey stages | Golden tables, operational decision-making, AI-first | 00:46 |
| Gotham | Palantir's original product, still powers intel and defense applications | 01:49 |
| Design principles | Domain-driven design, Don't Repeat Yourself (Rule of Three), Open-Closed, Producer Extends Consumer Super (PECS) | 03:31 |
| Rule of Three | If you built the same thing three times, refactor | 04:11 |
| Interface example | Building interface implemented by three object types (restaurant plus two others not captured); arena also extends schedulable resource | 07:42 |
| Foundry Ontology inheritance | Multi-inheritance; interfaces can extend other interfaces | 08:21 |
| Struct example fields | Address: Street Address, City, State, Postal Code; Gotham example Nørregade 42, Copenhagen | 12:57 |
| New features introduced | Reducers and struct main fields | 15:12 |
| Security levels shown | Dataset-backed, row-wise, cell-level, sub-cell, entity resolution via derived properties | 20:13 |
| Earlier launches referenced | Object Security Policies (Kevin and Laura), AIP Logic demo (Colton) | 20:23 |
| Legacy approach to cell security | Restricted views plus multi-dataset objects (MDOs) | 20:50 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:09 | a group lead uh at | a group lead | medium | Organization name dropped in raw; not completed |
| 13:54 | AIP Logic does ap- | AIP Logic does | high | Canonical product name; false start removed |
| 20:23 | object security policies | Object Security Policies | high | Canonical product name |
| 07:48 | and you can see that we've got restaurant | restaurant [transcript gap] | medium | Raw text cuts off between 07:48 and 07:54; two object types not captured |
| 11:38 | So, if you've built an OSDK | So, if you've built an OSDK [transcript gap] | medium | Raw text cuts off between 11:38 and 11:55 |
| 15:24 | could have different security | could have different security [transcript gap] | medium | Raw text cuts off between 15:24 and 15:53 |
| 03:58 | with objects | with objects [transcript gap] | medium | Raw text cuts off between 03:58 and 04:03; overlap and mixed timestamp styles merged elsewhere |
