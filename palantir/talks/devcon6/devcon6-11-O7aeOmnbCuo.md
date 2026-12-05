---
event: devcon6
index: 11
video_id: O7aeOmnbCuo
title: "Deep Dive: Design Patterns for Human-Agent Collaboration"
url: https://www.youtube.com/watch?v=O7aeOmnbCuo
duration: 16:52
session_type: deep-dive
speakers:
  - name: Emmeline
    role: Product designer, Palantir
  - name: Lida
    role: Product designer, Palantir
  - name: Filip
    role: Product designer, Palantir
products: [Agent Engine, Orchestrator, OSDK, AI FDE, Foundry, Ontology]
organizations: [Palantir]
summary: Three Palantir product designers present design patterns for human-agent collaboration, organized as common UX mistakes and fixes. The mistakes are opaque agent decisions, agent workflows separated from human workflows, and plain markdown responses that are dead ends. A bonus section addresses apps that look like AI slop, proposing a shared OSDK components library, design.md and agent skills, including skills as Foundry resources supported in AI FDE.
keywords: [design patterns, human-agent collaboration, ux, trust, attribution, agent chat, multi-agent, ai slop, osdk components, design.md, agent skills, ai fde, storybook]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-11-O7aeOmnbCuo.md
corrections: 9
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Deep Dive: Design Patterns for Human-Agent Collaboration

## TL;DR
- Designing for agents shifts from human-computer interaction to human-computer-agent interaction, with agents working at roughly 10 times the velocity of human designers, per the speakers.
- Mistake 1: users do not understand how agents reach decisions; fixes include showing who was involved (human or agent) and expandable cards for reasoning.
- Mistake 2: agent chat isolated from the main workflow; the fix is integrating agent status, multiple options, AI attribution markers, reasoning, sources and edit-before-approve into the work surface.
- Mistake 3: plain markdown responses are dead ends; the fix is rendering sources, ontology references, linked sub-agents, collapsible chain of thought, code snippets and artifacts.
- Bonus: AI-slop UIs share indigo/pink/purple gradients, glassmorphism and emoji; at scale they cause inconsistency across apps.
- Three tools: a shared OSDK components library (object table, filter list, file viewer, action forms), design.md exportable from Storybook, and agent skills, which can be Foundry resources supported by AI FDE.

## Outline
1. [00:00-02:14] Introduction and why designing for agents is changing
2. [02:14-05:05] Mistake 1: users do not understand how agents decide
3. [05:05-08:16] Mistake 2: human and agent workflows are separated
4. [08:16-10:52] Mistake 3: plain markdown responses are dead ends
5. [10:52-16:12] Bonus: avoiding AI slop
   5.1 [11:45-12:22] Recognizing the pattern
   5.2 [12:25-13:43] Why inconsistency matters at scale
   5.3 [13:49-15:50] Three tools: OSDK components, design.md, agent skills
6. [15:50-16:52] Summary and closing

## Transcript
### [00:00-02:14] Introduction

[00:00] **Emmeline:** Hello, everybody. Thanks for joining us. Today, we're going to be talking about design patterns for human-agent collaboration. I'm Emmeline, this is Lida and Filip. We're product designers at Palantir who have worked on designing agentic apps for both our internal products and for businesses. We've worked a lot with different customers and different use cases and have found really interesting design challenges designing for the AI landscape. For the last few years, AI design patterns have been changing really fast. As agents become more and more powerful, everyone in this room is now dealing with so many new design challenges designing for agents. We all remember designing for our users using human-computer interaction principles, but now we have to do human-computer-agent principles, with agents that work at 10 times the velocity of our human designers. So, today, we'll talk about what's changed designing in the age of AI, common UX mistakes that we've seen in the field, and fun bonus tips for how to make your AI apps not look like slop.

[01:03] **Emmeline:** Cool. So, take the humble chatbot interface today. This is the interface that most of us are very comfortable and familiar interacting with AI today. But as you've seen in all these really cool keynotes with Agent Engine, Orchestrator, durable functions, all these things, we're now dealing with designing UI complexity of agents spawning other agents, working alongside our users, which means our whole interface paradigm is about to change. So, as builders and designers in this room, our job is to help our users get familiar with this rapidly changing technology, both for interactive agents and long-running agents. We're going to talk about a couple of UX mistakes we've seen in the field that builders and ourselves have made, and UX patterns that we have found to improve making human-agent interaction a bit more legible. Now, a lot of these UX mistakes we'll see are maybe small, kind of obvious in isolation, but as we've heard all throughout today, designing in this age of AI is all about trust. And a lot of UX principles is about building trust for users to make sure they feel like we're understanding their workflows and how agents will work alongside them.

### [02:14-05:05] Mistake 1: users do not understand how agents decide

[02:14] **Emmeline:** So, first, mistake number one: a lot of users don't actually understand how agents get to a decision. We're going to talk about this UI where a designer worked with a health agency and the builders had built a bunch of logic functions to generate outbreak investigations. And this helped users monitor and make decisions about potential outbreaks. So, looking at this UI, a few things feel a little off. What are your thoughts?

[02:39] *[Source gap: no text between 02:39 and 03:50; the transcript resumes mid-sentence.]*

[03:50] **Emmeline:** ...time thinking about how the analyst could quickly understand what was going on, rather than exposing the full LLM reasoning. This allowed users to more quickly see who was involved in the decision-making, whether that was a human or an agent, and then allow our users to discover the little cards to see more reasoning if they wanted to, rather than exposing it all up front. So, as systems become more and more complex, we also iterated on some other patterns to show complex systems. So, some inspiration for your next project as you build more multi-agent systems: on the left, we designed a node layout to represent an orchestrator agent, and that was responsible for reaching out to a broader agent network. Technical users love to see the granularity, to see exactly where in the agent chain it called out to other agents. But it's a little technical for maybe your common analyst, so on the right we have a simpler representation of multiple agents in a chronological timeline that allows you to see, "Hey, what has spawned off? What was the output?" So, remember, as you design complex agent systems for your end users, remember that agent outputs are still non-deterministic, and add ways that users can understand how those decisions are being made. I'll pass it off to Filip to talk about the next mistake.

### [05:05-08:16] Mistake 2: human and agent workflows are separated

[05:05] **Filip:** Thank you, Emmeline. Let's take a look at common mistake number two: humans and agent workflow are separated. We are looking at an AI-powered application for managing legal agreements. The first thing that stood out to me is the deployment of the agent chat feature, quite isolated from the main workflow. Lida, what do you think?

[05:28] **Lida:** Well, when the chat is detached from the main workflow, it usually does not have any context of what the user is working on. Also, when the plan of action is generated in the chat, to use it, the user has to manually copy-paste it into the input box in the middle, which to me feels like a broken workflow. In the meanwhile, any further iterations on the response will have to happen separately in the chat interface, in that chat panel, forcing the users to repeat the broken workflow again and again in the future.

[06:04] **Filip:** Now, let's look at how we avoided similar issues in another application. Specifically, an example of effectively integrating agent workflow right where users are doing their work. This is a fund formation engine, designed for one of the largest law firms. In this workflow, where lawyers are reviewing and authoring complex fund agreements under serious pressure of time, the first thing to call out is an agent status. First of all, it shows the agent working within the context of the current task, and you can tell what the agent is actually doing by looking at the line items underneath. This keeps users in the loop, and trust builds even before the response arrives. Next, users are given multiple solutions to choose from, rather than a single AI response, which puts users in control of what will happen next. To provide a proper AI attribution, when hovering over the suggestion, you can see that a small marker indicates that this came from an agent, not a human, meaning, before moving forward, users have to review it. Besides the agent generating a proposal, it is also showing reasoning why the response is structured the way it is, and providing the original sources so that users can directly reference them and make an informed decision. And finally, users can make final edits to the proposed agent-generated solution right before approving it.

[07:37] **Filip:** In addition, here are two small details that are also very helpful to facilitate the collaboration. On the left, an agent asking users to provide additional context to improve [source cut] When an agent asks rather than assumes, it keeps people in the loop. On the right, an agent could partially fill out the response and ask a human to review it if it's not sure. In your future projects, instead of making agents and humans work separately, integrate agent workflows as your users do their work.

### [08:16-10:52] Mistake 3: plain markdown responses are dead ends

[08:16] **Filip:** Finally, let's take a closer look at mistake number three: plain markdown text responses are dead ends. In this example, we are looking at an application built to run agentic analysis. Let's give it some critique.

[08:32] **Lida:** Yeah, so I think the first thing I'm seeing is that the agent response is a huge block of text. There's no reference to resources. There's no sources, no ontology. It's pretty illegible, and I can't actually interact with it to take me to how the agent has made the decision inside the platform. The other thing we tried to do for this UI was build a visualization to give you an overview of what the chat responses could look like. But we didn't actually test the complexity of that scale, and you can see all the dots overlapping with each other. So, it's not scaling with the chat complexity as well.

[09:07] **Filip:** To address these pain points, we will enrich the responses with sources, ontology, and references. Now we are looking at a much more advanced version of the chat. As we redesigned this panel, we decided to render specific resources within the text itself. The corresponding subagents are linked as live entities. The knowledge nodes are referenced with IDs, and the ontology reference has its own special visual treatment in the chat. We also made components collapsible to allow users to peek into the agent's chain of thought, giving a detailed breakdown of all the events that happen from the prompt to the response. It is no longer just a large block of markdown text. This pattern also allowed us to give users access to exact code snippets and any artifacts generated in the process without overwhelming them up front. When we showed this to an executive, they were able to understand that the LLM response wasn't just made up, but actually was running code underneath the hood.

[10:19] **Filip:** Here is another example of a similar pattern from the earlier app. Here, we did not stop at just a block of text for the AI response rationale. We also added a list of sources located under the text block. And this allows users to cross-reference the original material and ensure the quality of the decision they are making. Remember, if you're just generating raw text as your agent response, think about how you can enrich the agent responses with the richness of the platform itself. Now, I'll pass it off to Lida to give us a visual bonus tip.

### [10:52-13:49] Bonus: avoiding AI slop

[10:56] **Lida:** Thank you. Okay. The last one is a bonus tip and it's about UI fixes, and specifically how do we stop our apps from looking like AI slop. As we all know, vibe coding has changed who gets to build. We can all make a product that actually works. But as the models get better at making things look more polished, they are also really, really good at making things look very similar. And users have started to notice that. As designers, that's now a real request for us: to make it look less AI-generated and build more trust with the user. So let's name the pattern. Look at the app on the screen right now. Filip, how do you [source cut]

[11:45] **Filip:** Well, first of all, the palette: indigo, pink, purple gradients everywhere, in the backgrounds, and in buttons, and even in the headers. Second, the glassmorphism. It is a beautiful effect, but it's been used everywhere and on everything. And third, emoji. You can just tell nobody really bothered to design something with real iconography. Also, the layout is not content-aware. For a data-heavy domain like this application, the agent chose a very low information density layout, which doesn't match the current use case.

[12:25] **Lida:** Thank you. Very good observation. Now you might say, those are very obvious, and it's easy to spot and also easy to fix. And I think you are totally right. With a little cleanup, or maybe if you use a better model, it can look fine, in a neat and clean app. However, here is where it actually breaks. If you're managing a team of more than one person, or if you're managing more than one product, it gets messy very quickly. If everyone is vibe coding with no shared guardrails, you get inconsistency. Each app on its own can look totally fine, but the problem shows up when you zoom out across 10 apps or 20 apps, and none of them agree with each other. For example, your primary color may shift from product to product. Some nav bars are on the top, some are on the side. Users now have to relearn your interface every single time they open a different tool, and the learning curve just goes straight up. And underneath that, it's worse for us. We end up with the same table component built five different times by five different people, each with slightly different behavior, which means five times the maintenance, five times the bugs, and a codebase that is getting harder and harder to maintain over time.

[13:43] **Lida:** So, how do we fix this without killing the speed that made vibe coding great in the first place? We're aware of this, thus we are presenting you three different tools, all designed to work with the agent, not against it.

### [13:58-15:50] Three tools: OSDK components, design.md, agent skills

[13:58] **Lida:** One: a shared OSDK components library. Earlier this year, we started pulling together the components we saw repeating across our products over and over. We have the object table, we have the filter list, we have the viewer that handles multiple different file types, we have action forms. And instead of agents reinventing those components from scratch, they are just there. They're also themable. As you can see, I'm pulling together the DevCon theme. And also, they know about your ontology, and also, they're already battle-tested.

[14:32] **Lida:** Two: design.md. You may wonder, what is a design.md? Here is an example. A design.md is a Markdown file that encodes your actual design opinion. It encodes your typography choices, your spacing, your color, your branding, in a format that the agent can read. And also, we now support getting a design.md directly in the OSDK components library Storybook. You can literally just modify the colors and export one directly.

[15:03] **Lida:** And three: agent skills. Those are reusable little packages of processes, workflows that an agent can actually reuse whenever it needs them, instead of always improvising every time. Here is an example of the front-end develop skill. And currently, we have a lot of opinionated design skills for you to start with. You can also create a skill as a Foundry resource, and AI FDE now supports using, creating, and also editing a skill. Here is an example. If I just mention something related to that skill, it will actually load the skill and start using it.

### [15:50-16:52] Summary and closing

[15:50] **Lida:** All right. Just to recap: next time you're building your product, now you know that you can start building with the OSDK shared components library. Now you know that you can use design.md to make it look cool and reflect your branding. And now you know that you can apply this to your other 10 or 20 different products with the help of agent skills. In summary, in this session, we covered trust and attribution, encouraging collaboration, enriching the response, and also UI fixes for human-agent design patterns. Please feel free to go ahead and snap a picture of this slide. I always find a summary slide is what people come back to later, and is what is most useful. And get ready to build your next agentic feature. I'll give 10 seconds for the slide.

[16:45] **Lida:** Okay. Let's design and build a better human-agent collaborative world together. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Agent velocity claim | Agents work at 10 times the velocity of human designers | 00:46 |
| Inconsistency example | Same table component built five times by five people = five times the maintenance and bugs | 13:23 |
| Scale of inconsistency | Problem shows across 10 or 20 apps | 12:56 |
| OSDK components named | Object table, filter list, multi-file-type viewer, action forms | 14:08 |
| design.md support | Exportable directly from the OSDK components library Storybook | 14:51 |
| AI FDE capability | Using, creating and editing skills (skills as Foundry resources) | 15:27 |
| Session recap themes | Trust and attribution, encouraging collaboration, enriching the response, UI fixes | 16:13 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:07 | Lida and Philip / Filip | Lida and Filip | medium | Intro spelling "Philip"; later speech and labels use Filip |
| 03:50 | Emily | Emmeline | medium | Speaker label differs; same presenter as intro "Emmeline" |
| 05:28 | Leader | Lida | medium | Name misheard; matches intro "Lida" |
| 08:32 | Speaker 2 | Lida | low | Inferred from turn order after Filip asks for critique |
| 09:07 | Speaker 1 | Filip | low | Inferred: Filip continues mistake 3 and hands off to Lida |
| 10:56 | Speaker 3 | Lida | medium | Hand-off "pass it off to Leader" (Lida) |
| 11:45 | Speaker 2 | Filip | medium | Responds to question addressed to Philip/Filip |
| 12:25 | Speaker 1 | Lida | medium | Continues bonus section presented by Lida |
| 01:14 | agent engine, orchestrator | Agent Engine, Orchestrator | high | Canonical product names |
