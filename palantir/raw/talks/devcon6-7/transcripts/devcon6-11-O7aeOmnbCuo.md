# Deep Dive: Design Patterns for Human-Agent Collaboration | DevCon 6

- **Event**: `devcon6` (#11)
- **URL**: https://www.youtube.com/watch?v=O7aeOmnbCuo
- **Duration**: `16:52` (`1012`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=5`, `input_tokens=96064`, `output_tokens=5101`)

---

[00:00] [Speaker 1]: Hello, everybody. Thanks for joining us. [00:02] Today, we're going to be talking about design patterns [00:04] for human-agent collaboration. [00:07] I'm Emmeline, this is Lida and Philip. [00:09] We're product designers at Palantir [00:11] who have worked on designing agentic apps [00:14] for both our internal products and for businesses. [00:17] We've worked a lot with different customers [00:20] and different use cases and have found really interesting [00:23] design challenges designing for the AI landscape. [00:26] For the last few years, [00:28] AI design patterns have been changing really fast. [00:30] As agents become more and more powerful, [00:32] everyone in this room is now dealing with the [00:35] so many new design challenges designing for agents. [00:38] We all remember designing for our users, using like human [00:41] like computer interaction principles, [00:43] but now we have to do human-computer-agent principles [00:46] um who work now at 10 times the velocity [00:48] of our human designers. [00:51] So, today, [00:52] we'll talk about what's changed designing in the age of AI, [00:55] common UX mistakes that we've seen in the field, [00:58] and fun bonus tips for how to make your AI apps [01:01] not look like slop. [01:03] Cool. So, take the humble chat bot interface today. [01:06] This is the interface that most of us are very comfortable, [01:09] familiar interacting with AI today. [01:13] But [01:14] as you've seen all these really cool keynotes with agent engine, [01:16] orchestrator, durable functions, all these things, [01:19] we're now dealing with [01:21] designing UI complexity of agents spawning other agents, [01:24] working alongside our users, [01:27] which means our whole interface paradigms about to change. [01:31] So, as builders and designers in this room, [01:34] our job is to help our users get familiar [01:37] with this rapidly changing technology [01:39] both for interactive agents and long-running agents. [01:42] We're going to talk about a couple of UX mistakes [01:44] we've seen in the field that builders [01:46] and ourselves have made and UX patterns [01:48] that we have found to improve [01:51] making human-agent interaction a bit more legible. [01:54] Now, a lot of these UX mistakes we'll see are [01:56] maybe small, kind of obvious in isolation, [02:00] but as we've heard all throughout today, [02:02] designing in this age of AI is all about trust. [02:04] And a lot of about UX principles is about building trust [02:07] for users to make sure they feel like [02:09] we're understanding their workflows and how agents will work [02:11] alongside them. [02:13] So, [02:14] first mistake number one, [02:16] a lot of users don't actually understand [02:18] how agents get to a decision. [02:20] We're going to talk about this UI [02:22] where a designer worked with a health agency [02:25] and the builders had built a bunch of logic functions [02:28] to generate outbreak investigations. [02:30] And this helped users monitor [02:32] and make decisions about potential outbreaks. [02:35] So, looking at this UI, [02:37] a few things feel a little off. [02:39] What are your thoughts?
[03:50] **Emily:** time thinking about how the analyst could quickly understand what was going on, rather than exposing the full LLM reasoning.  
[03:57] This allowed users to more quickly see who was involved in the decision-making, whether that was a human or an agent, and then allow our users to discover  
[04:06] the little cards to see more reasoning if they wanted to, rather than exposing it all up front.  
[04:10] So, as systems become more and more complex,  
[04:14] we also iterated on some other patterns to show complex systems. So, some inspiration for your next project as you build more multi-agent systems:  
[04:22] on the left, we designed a node layout to represent an orchestrator agent, and that was responsible for reaching out to a broader agent network.  
[04:31] Technical users love to see the granularity, to see exactly where in the agent chain called out to other agents.  
[04:37] But a little technical for maybe your like common analyst, so on the right we have a simpler representation of multiple agents,  
[04:43] in a chronological timeline that allows you to see, "Hey, what has spawned off? What was the output?"  
[04:49] So, remember, as you design complex agent systems for your end users,  
[04:54] uh remember that agent outputs are still non-deterministic.  
[04:57] And add ways that users can understand how those decisions are being made. I'll pass it off to Filip to talk about the next mistake.  
[05:05] **Filip:** Thank you, Emily.  
[05:07] Let's take a look at the common mistake number two:  
[05:10] hum- humans and agent workflow are separated.  
[05:14] We are looking at AI-powered application for managing legal agreements.  
[05:18] The first thing that stood out to me is deployment of the agent chat feature, quite isolated from the main workflow.  
[05:25] Leader, what do you think?  
[05:28] **Leader:** Well, when the chat is detached from the main workflow, it usually does not have any context of what the user is working on.  
[05:35] Also, when the plan of the action, uh,  
[05:40] is generated on the chat, to use it, the user have to manually copy-paste it to put it into the input box in the middle,  
[05:48] which to me feels like a broken workflow.  
[05:51] In the meanwhile, any further iterations on the response will have to happen separately in the chat interface,  
[05:58] uh in that chat panel, forcing the users to repeat the broken workflow again and again in the future.  
[06:04] **Filip:** Now, let's look how we avoided the same similar issues in as- another application. Specifically, an example of effectively integrating agent workflow  
[06:14] right where users are doing their work.  
[06:17] This is a fund formation engine, designed for one of the largest legal law firms.  
[06:23] In this workflow, where lawyers are reviewing and authoring complex fund agreements, under serious pressure of time,  
[06:30] the first thing to call out is an agent status.  
[06:33] First of all, it shows the agent working within the context of the current task,  
[06:38] and you can tell what the agent is actually doing by looking at the line items underneath.  
[06:44] This keeps users in the loop, and trust builds even before the response even arrives.  
[06:50] Next, users are given multiple solutions to choose from, rather than a single AI response,  
[06:57] which puts users in control of what will happen next.  
[07:01] To provide a proper AI attribution, when hovering the suggestion, you can see that a small marker  
[07:07] indicates that this came from an agent, not a human,  
[07:11] meaning, before moving forward, users have to review it.  
[07:15] Besides the agent generating a proposal, it also showing reasoning why the response is structured the way it is,  
[07:22] and to provide the original sources so that users can directly reference them and make an informed decision.  
[07:29] And finally, users can make final edits to the proposed agent-generated solution  
[07:34] right before approving it.  
[07:37] In addition, here are two small details that also very helpful  
[07:43] to facilitate the collaboration. On the left, an agent asking users to provide the additional context  
[07:49] to improve
[07:52] When agent asks  
[07:54] rather than assumes, it keeps  
[07:56] people in the loop.  
[07:58] On the right, an agent could partially fill out  
[08:00] the response and ask human to review it if it's not sure.  
[08:06] In your future project, instead of making agents and humans work separately,  
[08:11] integrate agent workflows  
[08:13] as your users do their work.  
[08:16] Finally,  
[08:17] let's take a closer look at the mistake number three.  
[08:20] Plain markdown text responses are dead ends.  
[08:24] In this example, we are looking at the application built to run agentic analysis.  
[08:30] Let's give it some critique.  
[08:32] **Speaker 2:** Yeah, so I think the first thing I'm seeing is that the agent response is a huge block of text. There's no reference to resources. There's no sources,  
[08:41] ontology. It's pretty illegible, and I can't actually interact with it to take me to how the agent has made the decision inside the platform.  
[08:50] The other thing we try to do uh for this UI was  
[08:54] build a visualization to give you an overview of what the chat responses could look like. But we didn't actually test the complexity of that scale, and you can see all the dots kind of overlapping with each other. So, it's not scaling with the chat complexity as well.  
[09:07] **Speaker 1:** To address these pain points, we will enrich the responses with sources,  
[09:12] ontology, and references.  
[09:15] Now we are looking at a much more advanced version of the chat.  
[09:19] As we redesigned this panel,  
[09:21] we decided to render specific resources within the text itself.  
[09:25] The corresponding subagents are linked as live entities.  
[09:29] The knowledge nodes are referenced with IDs,  
[09:32] and the ontology reference has its own special visual treatment in the chat.  
[09:37] We also made components collapsible to allow users to peek into the agent chain of thought,  
[09:43] giving a detailed breakdown of all the events that happen  
[09:47] from the prompt to the response.  
[09:51] It is no longer just a large block of a markdown text.  
[09:55] This pattern also allowed us to give users access to exact code snippets  
[10:01] and any artifacts generated in the process without overwhelming them upfront.  
[10:07] When we showed this to an executive, they were able to understand that LLM response wasn't just made up, but actually was running code underneath the hood.  
[10:19] Here is another example of a similar pattern from the earlier app.  
[10:23] Here, we did not stop at just block of text for the AI response rationale.  
[10:28] We also added a list of sources  
[10:31] located under the text block. And this allows users to cross-reference  
[10:36] the original material and ensure the quality of the decision they are making.  
[10:41] Remember,  
[10:42] if you're just generating raw text as your agent response,  
[10:46] think about how you can enrich the agent responses  
[10:49] with the richness of the platform itself.  
[10:52] Now, I'll pass it off to Leader to give us a visual bonus tip.  
[10:56] **Speaker 3:** Thank you.  
[11:00] Okay. The last one, it is a bonus tip and it's about UI fixes  
[11:06] and specifically how do we stop our apps from looking like AI slop.  
[11:11] As we all know, vibe coding has changed who gets to build.  
[11:14] We can all make a product that actually works.  
[11:17] But as the model gets better at making things make uh look more polished,  
[11:21] they are also really really good at making things look very similar.  
[11:25] And users have started to notice that.  
[11:27] As designers, that's now a real request for us to make it look less like AI generated and build more trust with the user.  
[11:35] So let's name the pattern.  
[11:37] Look at the app on the screen right now.  
[11:39] Philip, how do you
**[11:45] Speaker 2:** Well, first of all, the palette: indigo, pink, purple gradients everywhere, in the backgrounds, and in buttons, and even in the headers.

**[11:53] Speaker 2:** Second, the glassmorphism. It is a beautiful effect, but it's been used everywhere and in on everything.

**[12:01] Speaker 2:** And third, emoji. You can just tell nobody really bothered to design something with a real iconography.

**[12:09] Speaker 2:** Also, the layout is not content-aware. For a data-heavy domain like this application, the agent choose a very low information density layout, which doesn't match the current use case.

**[12:22] Speaker 1:** Thank you. Very good observation.

**[12:25] Speaker 1:** Now you might say, those are very obvious, and it's easy to spot and also easy to fix. And I think you are totally right. With a little clean up, or maybe you use a better model, it can look fine, in a neat and clean app.

**[12:39] Speaker 1:** However, here is where it actually breaks. If you're managing a team that is more than one people, or if you're managing more than one product, and then it gets messy very quickly. If everyone is vibe coding with no shared guardrails, you get inconsistency.

**[12:56] Speaker 1:** Each one app on its own can look totally fine here, but the problem shows up when you zoom out across 10 apps or 20 apps, and none of them agree with each other.

**[13:07] Speaker 1:** For example, your primary color may shift from product to product.

**[13:12] Speaker 1:** Some nav bar is on the top, some is on the side. Users now have to relearn your interface every single time they open a different tool, and the learning curve just goes straight up.

**[13:23] Speaker 1:** And underneath that, it's worse for us. We end up with the same table component built five different times by five different people, and also each with slightly different behavior, which means five times the maintenance, five times the bugs, and a codebase that is getting harder and harder to maintain over time.

**[13:43] Speaker 1:** So, how do we fix this without killing the speed that made vibe coding great in the first place?

**[13:49] Speaker 1:** We're aware of this, thus, we are presenting you three different tools, all designed to work with the agent, not against it.

**[13:58] Speaker 1:** One: shared OSDK components library. Earlier this year, we started pulling together the components we saw repeating across our products over and over.

**[14:08] Speaker 1:** We have object table, we have filter list, we have the viewer that handle multiple different file types, we have action forms. And instead of agent reinventing those components from scratch, they are just there.

**[14:21] Speaker 1:** They're also themable. As you can see, I'm pulling together the DevCon theme. And also, they knows about your ontology, and also, they're already battle-tested.

**[14:32] Speaker 1:** Two: design.md. You may wonder, what is a design.md? Here is an example. A design.md is a Markdown file that encodes your actual design opinion.

**[14:42] Speaker 1:** It encodes your typography choices, your spacing, your color, your branding, in a format that the agent can read.

**[14:51] Speaker 1:** And also, we now support getting a design.md directly in the OSDK components library Storybook. You can literally just modify the colors and export one directly.

**[15:03] Speaker 1:** And three: agent skills. Those are reusable little package of processes that are workflow uh uh agent can actually reuse whenever it needs it, and instead of always improvising it every time.

**[15:17] Speaker 1:** Here is an example of the front-end develop skill.

**[15:22] Speaker 1:** And currently, we have a lot of opinionated design skill for you to start with. You can also create a skill as a Foundry resource, and
[15:23] we have a lot of opinionated design skill for you to start with.  
[15:27] You can also create a skill as a Foundry resource, and AI FDE  
[15:31] now support using, creating, and also editing a skill.  
[15:35] Here is an example. For example, if I just  
[15:38] mention something related to that skill, and then it will actually load the skill and actually started using it.  
[15:50] All right. Just to recap:  
[15:52] next time you're building your product,  
[15:54] now you know that you can start with building with OSDK, share components library.  
[15:59] Now you know that you can use design.md to make it look cool and also your branding.  
[16:04] And now you know that you can apply this to your other 10  
[16:08] or 20 different products with the help of the agent skill.  
[16:13] In summary, in this session, we covered trust and attribution,  
[16:17] encouraging collaboration,  
[16:19] enriching the response, and also UI fixes for human-agent design patterns.  
[16:24] Please feel free to go ahead and snap a picture of this slide. Always find a summary slide is what people comes back to later,  
[16:31] and is what is most useful.  
[16:33] And get ready  
[16:35] to build your next agentic feature.  
[16:39] I'll give 10 seconds for the slide.  
[16:45] Okay. Let's design and build a better human-agentic,  
[16:48] collaborative world together. Thank you.
