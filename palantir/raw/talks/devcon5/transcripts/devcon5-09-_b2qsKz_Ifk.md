# Deep Dive: Advanced Ontology | DevCon 5

- **Event**: `devcon5` (#9)
- **URL**: https://www.youtube.com/watch?v=_b2qsKz_Ifk
- **Duration**: `24:39` (`1479`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=7`, `input_tokens=140552`, `output_tokens=8753`)

---

Here is the verbatim transcript of the spoken content within the specified timeframe (00:00 to 04:00):

[00:00] _[Applause]_

[00:05] **Landon Carter**: Hi, everyone. Thanks for coming. I'm Landon. I'm a group lead uh at

[00:09] uh and I work on the Ontology here at Palantir. Hopefully, you've heard of it.

[00:13] Um today, we're going to be talking about some advanced Ontology features, but really we're going to be talking about mastering the underlying primitives.

[00:21] We've been adding a lot of new features to the Ontology lately. Some you may be aware of and have seen at DevCon launches, some you might not have seen yet.

[00:29] Um you also might not understand the intention behind these features or quite how they all fit together.

[00:34] This session is going to walk through the features, why we've built them, and how we are putting them together.

[00:39] Um this is going to be a deep look at some of our problem-solving, showing how we're turning problems into products.

[00:46] Sweet. Let's talk a little bit about the journey of the Ontology.

[00:50] We started with golden tables. This is about getting your data integrations right,

[00:54] pulling all of your data from disparate sources,

[00:57] uh collecting it in one place, making it easy to use, and eventually getting it into the Ontology.

[01:03] Next, we step to operational decision-making.

[01:06] This is about capturing the kinetics of your organization through things

[01:10] like actions, logic, functions, etc.,

[01:13] um and integrating all of the models as well.

[01:16] It's about taking data into the system,

[01:18] doing compute inside the system, making those operational decisions, and then getting it out of the system into the real world where it can have real effects.

[01:26] And finally, we move to AI-first.

[01:29] Now, we're starting to integrate LLMs into the system. We're starting to layer on automation

[01:34] that is going to be

[01:36] uh mechanizing all of those uh kinetics that you've already captured in your actions, functions, etc.

[01:44] Now, before we dive into the features, I also want to take a look back in history

[01:49] uh towards Gotham, which was Palantir's original product.

[01:52] Gotham is used to power all of our uh intel and defense applications. Still is.

[01:58] Um and we have a long history of uh developing the Gotham product.

[02:04] In the past, uh a lot of the intelligence workflows uh made very, very heavy use of unstructured data, right? You can think about reports coming in, PDFs,

[02:13] documents, etc. And analysts sitting, toiling for hours, trying to extract that data out of them. And Gotham was built to

[02:20] um help them ontologize that data, help them capture that value.

[02:24] So, my point here is that we've been at this for a long time,

[02:27] and we're very good at helping you capture that nuggets of information out of your unstructured data.

[02:34] And with the advent of AI-first workflows, LLMs themselves are very good at capturing this unstructured data.

[02:42] Overall, uh the Ontology that we've built out through Gotham and now through Foundry and then AIP,

[02:47] uh has been battle-tested and has a huge amount of depth of features, as you've seen throughout this presentation and in prior DevCons.

[02:56] We don't really think that any AI lab is going to magic an ontology into existence that's as deep,

[03:01] well-built, or battle-tested as this one.

[03:04] Okay.

[03:05] As we go into the features, I'm going to be hitting on these four Ontology design principles,

[03:10] and this is really the crux of what I want you to take away from this presentation.

[03:14] These Ontology design principles are lessons that we've learned from the field over many years of tradecraft.

[03:20] These are the things that our forward-deployed engineers are using and thinking about when they are helping you to to design your ontologies.

[03:28] Um we've broken this down into four principles for this presentation.

[03:31] First and most importantly, we have domain-driven design.

[03:35] This is about capturing the semantic intent of your data. This is about the fact that most of your real-world objects should be represented one-to-one in the virtual twin that is your ontology,

[03:45] right? This is not a virtual twin of your data sets into the ontology. This is a virtual twin of what really exists out in the world.

[03:53] By structuring your data and your ontology to capture all of this semantic information,

[03:58] uh with objects
[04:03] um you're going to find it much more intuitive to use, and also your agents are going to find it much more intuitive to use.  
[04:09] Um.  
[04:11] Next we have uh "Don't Repeat Yourself", using the Rule of Three, which is to say: if you've built the same thing three times,  
[04:18] you should probably try to refactor and capture that  
[04:22] common workflow or that common data.  
[04:25] Um again, this is going to help both you to navigate your ontology and your agents to navigate your ontology.  
[04:31] So,  
[04:32] uh this is going to help a lot with context management rather than having to sift through 12 object types that all look more or less identical,  
[04:39] uh but maybe are used for slightly different niches of data or like by slightly different teams at your organization.  
[04:45] If you capture all of that into one object type or into interfaces, as we'll see later,  
[04:50] uh you can avoid repetition and it'll be much easier for you to manage  
[04:54] uh and figure out like what is the canonical representation of this data, what is the canonical workflow.  
[04:58] And, again, this'll help your agents with context management.  
[05:02] These next two are going to borrow some uh language from Java.  
[05:06] Uh I'm a Java developer,  
[05:09] um so, uh bear with me for a second here.  
[05:12] We have "Open for extension, and Closed for modification," typically shortened to "Open-Closed".  
[05:16] What this means is that you are capturing the nuggets of your workflow  
[05:21] um in a way that you you've kind of like locked away this like most critical, core pieces,  
[05:27] right? That's closed for modification.  
[05:28] No one's going to like accidentally break your core workflows.  
[05:32] At the same time, you want that to be open for extension so that other developers in your enterprise can build off of your core data model.  
[05:39] So, they're going to extend it with new workflows, with new types of data that fit into common interfaces, as we'll cover later.  
[05:46] Next, we have "Producer Extends, Consumer Super" (PECS),  
[05:51] um also known as "covariance and contravariance".  
[05:54] Again, this is a bit of a Java term, so bear with me.  
[05:56] But, basically, what that means is that you can have a plug-and-play ontology,  
[06:01] which is to say, if you've designed things on interfaces,  
[06:04] uh you can extend them and you can consume from things that  
[06:08] uh, you know, you  
[06:09] you can use superclasses to uh consume them as well.  
[06:14] You'll also see a couple of books down here that I would recommend on the topic overall.  
[06:18] And, for all of the software developers, what you're probably realizing is that these four ontology design principles that I've just laid out  
[06:26] are, in fact, software design principles.  
[06:28] This is really one of the key insights you should take away.  
[06:30] The ontology is effectively the software that's powering your organization.  
[06:35] Because of this,  
[06:36] uh we can  
[06:38] uh borrow lessons from the long history of programming language research, software engineering research.  
[06:43] Uh I've read actually some really exciting papers about it,  
[06:46] and those are the types of uh open source projects and places that we see this, you know, not just in Palantir's ontology, but elsewhere in the world,  
[06:54] and we can draw lessons from uh all of this open-source intelligence, everything else that people have been trying.  
[07:00] In summary,  
[07:02] uh over the time and battle testing of all of our various deployments, all of our various enterprises across government, across commercial, across lots of different regions of the world,  
[07:12] these are the four principles that I wanted to focus on today.  
[07:15] Um they've been,  
[07:17] as I said,  
[07:17] uh proven themselves over time, they've been battle-tested,  
[07:20] and they're the principles that we've found the most success with when designing the most functional ontologies in the world.  
[07:26] I wanted to start with interfaces, which we've talked about at a couple of previous DevCons.  
[07:31] The idea of interfaces is that you can have interface-powered workflows  
[07:35] that then work off of any of the object types that implement those interfaces, either all together or one at a time.  
[07:42] So, in this example here, we've got some  
[07:44] uh interface-powered workflow that's going to be built on the building interface,  
[07:48] and you can see that we've got restaurant
[07:54] as three different object types that implement the building interface.  
[07:57] And so, either we can apply our workflow across all three of them all at once,  
[08:01] or we can kind of have a a picker maybe when we go into this workflow about  
[08:04] "Oh, I'm going to be looking at restaurants today,"  
[08:06] uh and I don't need to build three copies of the same app  
[08:09] for each of these three workflows, or each of these three um data environments.  
[08:15] You can also see that over on the right there,  
[08:18] arena also extends schedulable resource.  
[08:21] This is important. The Foundry Ontology is multi-inheritance,  
[08:25] so you can use the arena in both  
[08:27] workflows built around buildings  
[08:29] or workflows built around schedulable resources.  
[08:32] Say that you're trying to schedule a game, you might need to schedule um you know, some events  
[08:36] uh as well as a building, you can use the arena for both of those.  
[08:41] Uh not really shown here, but I also wanted to highlight that interfaces are  
[08:45] uh multi-level, so you can have interfaces that extend other interfaces for uh more complex uh workflows.  
[08:54] Okay, let's tie that back to our ontology design principles.  
[08:58] First and most importantly, we have domain-driven designs.  
[09:01] Interfaces are going to let you think abstractly without hyperfixating on any specific data set quirks that you might have.  
[09:07] One of the worst patterns that I see—  
[09:09] uh not to call out anyone that's done this before—  
[09:12] but is to go through Pipeline Builder and just kind of click "Next, Next, Next",  
[09:17] "Ontologize", and click "Map all of my properties."  
[09:20] That's going to result in you effectively just copying whatever your upstream data set is,  
[09:25] which is fine as a starting point, great as a starting point,  
[09:28] but  
[09:30] uh it doesn't  
[09:31] allow you the uh time to actually like step back from the problem and think through your workflows from first principles.  
[09:38] Overall, the goal is that with a well-designed ontology,  
[09:41] using it should feel very intuitive.  
[09:44] You should be able to  
[09:46] uh enter a flow state when you're trying to work with it, as well as your agents.  
[09:49] You should have API names that make sense, you should have links that make sense.  
[09:54] The more that your ontology represents what you're actually dealing with in the real world,  
[09:58] the more flexible and scalable you'll find it to be.  
[10:02] Next, interfaces help you to not repeat yourself, right?  
[10:04] I've talked about how this um  
[10:07] uh buildings interface lets us build a buildings workshop,  
[10:10] and then that can be used for our three different object types,  
[10:13] right? So, interfaces make it much easier to avoid workflow duplication.  
[10:19] Next,  
[10:20] open for extension and closed for modification.  
[10:22] So, you can imagine that this building interface is something that's like  
[10:25] core to our enterprise. It's been battle-tested, it's uh been refined over time.  
[10:31] We figured out like what are the critical properties here,  
[10:34] what are the critical links that it might have.  
[10:37] We want to lock those down, so we're going to uh, you know, close that interface for modification so that no one accidentally messes it up,  
[10:44] while still leaving it open for extension. So, new, other builders in your organization uh can extend it with new workflows, new object types, etc.  
[10:54] Because the ontology is multi-inheritance,  
[10:59] um  
[10:59] you also can uh favor composition over inheritance.  
[11:02] Again, this is a really common software debate, composition versus inheritance.  
[11:07] Um and for our example of the sports arena, you can see that it extended  
[11:10] both building and schedulable  
[11:13] independently, effectively composing those two topics  
[11:16] rather than uh trying to inherit this  
[11:19] weird schedulable building object or interface that you might have otherwise.  
[11:25] Finally, we have Producer Extends, Consumer Super (PECS), again called covariance and contravariance.  
[11:30] If you go look that up on Wikipedia, you'll find that this is a pretty common programming language term.  
[11:34] Uh effectively, what this means is that you have flexibility when you use interfaces.  
[11:38] So, if you've built an OSDK
[11:55] Uh on the other side of that, uh for super—this is a bit of a Java terminology, [11:59] but uh if you're trying to call a function on DevCon keynote, [12:02] which is to say like consume a DevCon keynote uh [12:06] uh uh object, you can safely call reschedule DevCon keynote [12:10] or you can call a function whose signature is reschedule [12:14] question mark super Event, right? So, uh you can call it [12:17] because uh DevCon keynote has a superclass of Event. [12:21] Again, Java terminology, if that doesn't make sense, that's fine. [12:24] Basically, what this means is that interfaces gives you flexibility with your workflows [12:28] and flexibility with your functions.  
[12:32] Next, I want to talk about structs. Uh this is a pretty old UI, [12:35] uh and I basically just wanted to hammer home again that like we've been at this for a long time. [12:39] This is our original Gotham Palantir Dynamic Ontology Manager, [12:43] P-DOM, uh and this is the address uh struct property that we have there.  
[12:47] Um and this is how uh the address struct shows up in uh in the Gotham front end. [12:53] So, you can see that the address is made up of multiple fields even though it's a single property. [12:57] So, we have Nørregade 42, which is the street address. We have Copenhagen, [13:01] which is the city. So, these are two different fields on our struct. [13:04] We're also capturing metadata. So, you can see that uh under the Sources, [13:08] uh you can see that this is Manually Entered Data as opposed to coming from one of our [13:12] upstream data sources. You can see who created it, when it was created, [13:16] when it was last modified, etc.  
Um and all of this is metadata that we've captured [13:20] directly alongside the property value as uh effectively additional struct fields.  
[13:26] How does this show up in Foundry? Um [13:29] You see something very similar now, right? You can define a struct property. In this case, we have [13:33] our same address on our Office Building example. You can see that the address has a Street Address, [13:37] City, State, and Postal Code. And then this also shows up in Actions, [13:41] where you get this uh fancy little drop down that kind of indicates to you [13:44] that these are grouped together.  
[13:47] We've also found that structs are very useful in the advent of LLMs, [13:51] right? As Colton was showing in his demo earlier, [13:54] AIP Logic does ap— uh does kind of behind-the-scenes capture some of the [13:58] reasoning for you, um but sometimes it's really useful to ontologize that for further processing. [14:03] So, this is a real-world example um of a [14:07] uh Slack helper uh bot basically that we've set up on one of our uh help-ontology [14:12] channels where people ask questions. And you can see that out of this AIP Logic, [14:16] we're capturing both the response that we want to pass along to the user, [14:19] we're capturing some metadata like the most relevant Slack message if this question has been asked before, [14:24] the most rel— relevant doc URL. Uh this is linked to our public docs page, [14:29] um as well as the reasoning that the LLM had behind its answer. [14:33] And we can use that for downstream processing.  
[14:36] So, if I actually go run this example, I ask, "How do I make a new object type?" [14:40] It gives me a response, and I'm capturing both, again, the response, [14:44] most relevant Slack message—it didn't need one because this is a very straightforward question. [14:48] We're capturing the most relevant doc URL, which is probably our page about object types, [14:53] and uh we're also capturing the reasoning if we wanted to look at that later as well.  
[14:59] Now, you might be asking this metadata it kind of goes against some of [15:03] our ontology design principles where we really want to focus on semantically relevant information. [15:08] That metadata is relevant, but it's not semantic, [15:12] right? To bridge this gap, we're going to also introduce two new features: [15:17] Reducers and Struct Main Fields.  
[15:20] One of the most powerful features of Gotham is that every property can have [15:24] multiple values. Could be coming from different data sources, could have different security
[15:53] So, what we're doing with reducers is we're pulling from that list of different addresses. In this case, we've said it as like, we're going to pull the most recent, the struct which has the most recent last-modified-on metadata property and basically bubble that one to the top. And what that means is that in many of our UIs, you'll see just that one address, right? That's the one that you want to focus on. And if you hover on it, or in some UIs there's like a expand or like a show more type of button, you'll see the rest of the addresses. You can search across all of them, but when you don't need to think about the full history, you just get to look at the single one.

[16:32] A similar concept applies for struct main fields. In this case, we've got a geolocation, and the main field is just going to be that single geopoint property. But we also want to capture metadata like when it was created, who created it, and so on. And so what we've defined here is that we've defined the value, which is the geopoint property, as the only struct main field. So, we can actually use this property, even though it's a struct, we can use it as if it was just a geopoint, right? We can use it in all of our geopoint workflows. It will show up as just a geopoint in the UI, and again, on hover, or if you need to, you can look through the additional metadata fields to to see that additional information.

[17:12] Bringing this back, again, to our ontology design principles: How do structs, reducers, and struct main fields fit into those? First, we have domain-driven design. Objects should represent semantically meaningful concepts, and this is perfect to do with structs. You don't have to separate each of the fields of the struct into different properties, right? This is a more semantic way to capture that data. And again, don't repeat yourself. Structs can also help capture the most important metadata in the most proximate location, which is associated with the rest of those properties. Otherwise, you might have to go pile those metadata fields onto a sidecar object or onto some other hidden properties.

[17:50] Okay, next I want to talk about derived properties. This is a very powerful feature. In this example here, we've got basically an org chart. So, we've got my object up there: Landon Carter, group lead, right? Team Ontology. But we want to add some additional fields, right? "Peeps" is basically our internal term for like people that report to me. So let's say, in this example, I have three peeps, and their peep names are 1, 2, and 3, right? I could capture that data by adding additional properties to the worker object to just write them there. That would be called denormalizing the data. I'm copying it around so that it's very useful to use in place. However, that can make the data very brittle, right? If one of my peeps decides to update their name, if I get a new peep, that data is already represented in the rest of the ontology through the links and the linked objects. With derived properties, I can leave my data in a normalized format, which is to say, I leave all of the data where it normally would live, and I can define the semantic business logic around how I would infer those property values. So, in this case, I've got my peep names, is I'm going to search around to my peep objects, and then I'm going to collect a list of the worker name property, so that's the names of all of my peeps. For the peep count, I'm just going to count the number of linked worker objects where I have a lead peep relationship with them, right? So, we're defining the business logic in our ontology to capture that in a very useful and productive way.

[19:15] Again, hammering home our ontology design principles, this is
[19:16] Again, hammering home our ontology design principles, this is capturing domain driven design, right?  
[19:22] Derived properties make it much easier to avoid data duplication and represent your objects in a semantic way  
[19:28] without having to deal with the brittleness of denormalizing your data.  
[19:33] Okay, this last section I'm going to kind of fly through.  
[19:36] This is a lot of very complicated ways to combine all of the features that we've talked about so far, as well as a few additional ones.  
[19:44] And what I really want you to take home from this is the depth that you can reach with the ontology when you layer all of these features together.  
[19:50] You don't really need to understand these examples. I'm just trying to show you the depth that you can achieve.  
[19:56] So,  
[19:57] one of the more powerful features of Gotham, as I said, is that properties can have multiple values at different security levels.  
[20:03] Let's talk about where you might want that in Foundry.  
[20:06] We're going to have, uh, now skipping to a different example, patients  
[20:10] and, uh,  
[20:11] data about them, right?  
[20:13] So we've got a few patients here, and at our level zero of security, we've just got dataset backed security, right?  
[20:19] All of these have the same security applied to them.  
[20:23] With row-wise security, which you can achieve through restricted views, or with object security policies that Kevin and Laura were launching earlier,  
[20:30] you can now say this row is secret, right?  
[20:35] Uh, Alex Karp is a VIP. Not everyone at the hospital needs to know that he's there.  
[20:39] But, you see some additional information that might need to be restricted.  
[20:43] You can step this up into cell-level security by combining row-wise security and column-wise security,  
[20:47] which again is what Kevin and Laura were talking about earlier.  
[20:50] With OSPs, this is very easy. You could also achieve this in the past with restricted views, plus multi dataset objects,  
[20:56] MDOs.  
[20:57] And now you can see that the patient note section has different security for different, uh, objects.  
[21:02] And you can see that that has a different security from other columns in our dataset.  
[21:08] You can step this up a level further though with derived properties to achieve sub-cell security.  
[21:13] So in this case, we've split the array of patient notes  
[21:18] so that each element of the array has its own unique security level. And you can see that some of our more sensitive patient notes,  
[21:24] like this patient suspects the spouse is poisoning him, uh, can be locked away with a more secret marking applied to it.  
[21:30] And then you can go a level further.  
[21:32] Gotham has a really powerful tool called entity resolution,  
[21:35] where if you notice in your data that actually I have two objects, I realize, uh, this was a data integration error, or I've just learned some new things,  
[21:43] I want to resolve them to be a single object.  
[21:46] You can do that as well.  
[21:48] So in this case, we've seen, uh, that we have a Diana Mercer and we have a Diane Mercer.  
[21:52] We've realized actually, this is actually just a single person. We should resolve them together.  
[21:56] With derived properties, if you link it up in just the right ways, you can achieve, uh, this entity resolution concept,  
[22:02] so that when you open up either the Diana Mercer object or the Diane Mercer object, you see properties from both  
[22:07] and they carry with them their individual original securities.  
[22:12] This is a very complex data model. You don't need to understand it, but this is how that works under the hood basically.  
[22:17] We've got, uh, basically two layers of objects, which is in this example like equipment and then equipment observations.  
[22:24] You can see a bunch of links between them about what's been resolved to what,  
[22:27] and you can see a three-step chain on the derived properties for how to ensure that whether you're looking at Equipment A  
[22:33] or Equipment B, you see the same data in either case. And if you were to resolve in a third Equipment C,  
[22:39] you would see that that immediately updates with all of the data from all three equipments.  
[22:45] Levels of security,  
[22:46] uh, again,  
[22:48] ontology design principles  
[22:49] empower you to do domain-driven design. You're expressing your security in a semantically precise way,  
[22:54] right?  
[22:55] Especially with object security policies, as you saw from Kevin and Laura's demo earlier,  
[22:59] you could see that directly in the ontology, you have security policies with names that make sense and which protect specific properties or specific rows of your data.  
[23:08] Finally, I'd like to introduce

<!-- segment 23:00-24:44 (untrimmed overlap) -->
[23:00] directly in the ontology, [23:01] you have security policies with names that make sense [23:03] and which protect specific properties or specific rows of your data. [23:08] Finally, I'd like to introduce object-backed link types. [23:11] It's another one of our more complex features. [23:13] In this, uh, returning to our, like, org chart example, [23:17] we have employees, and we have ventures, which is the team that they're working on, [23:20] and we also have a venture staffing, which connects them. [23:23] So, this venture staffing object captures some metadata about [23:27] when the employee worked on a particular venture. [23:29] Now, this is a kind of special case because [23:32] sometimes, in some workflows, you don't really care about the venture staffing. [23:34] You just want to see, [23:35] what are all of the teams that this person has ever worked on? [23:38] For that, you want to take a link directly from the employee to the venture. [23:43] And, with object-backed link types, [23:45] you can implement that link with the venture staffing object. [23:49] On the other hand, in some workflows, you do want to step through the venture staffing object [23:53] and filter based on those properties. [23:55] For example, if you want to find the current venture, [23:57] that's the process that you would use to do that. [23:59] How do object-backed links fit into our ontology design principles? [24:03] Once again, domain-driven design, [24:05] our most important principle. [24:06] Objects should represent semantically meaningful concepts, [24:09] and the links between them should represent semantically meaningful concepts. [24:12] Sometimes, the venture staffing is semantically meaningful. [24:15] Sometimes, it's just a helper object, and it needs to be hidden. [24:18] With object-backed link types, you can achieve both. [24:22] All right, I'd like to conclude by hammering, again, our four ontology design principles, [24:26] which is: domain-driven design, [24:28] don't repeat yourself, [24:29] open and closed, [24:30] and Producer Extends, Consumer Super. [24:33] Uh, I think with that, I will close it out and take any questions. [24:37] Thank you.
