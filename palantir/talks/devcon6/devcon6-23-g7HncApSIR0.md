---
event: devcon6
index: 23
video_id: g7HncApSIR0
title: "Startup Fellowship 002: Monq | DevCon 6"
url: https://www.youtube.com/watch?v=g7HncApSIR0
duration: 7:36
session_type: startup-fellowship
speakers:
  - name: Jared Staron
    role: Principal engineer, Monq
products: [Foundry, Ontology, OSDK]
organizations: [Monq, Pacific Aluminum Corp, Claude, Cursor, GitHub, React]
summary: Jared Staron presents Monq, an AI-powered procurement intelligence platform, and its Negotiation Intelligence Engine (NIE). The NIE generates a supplier negotiation playbook in one click and answers freeform questions through an agent. The stack has four layers on Foundry (data, Ontology, a Claude agent in a Foundry compute module, and a React UI using the OSDK) and is managed as infrastructure as code in a single GitHub monorepo via the Palantir MCP server and REST APIs. A demo shows playbook generation for Pacific Aluminum Corp and a follow-up question answered with MCP tools. Monq is onboarding production clients, starting with a major Turkish automotive manufacturer.
keywords: [procurement, negotiation intelligence engine, playbook, ontology, claude agent, compute module, osdk, infrastructure as code, mcp, monorepo, startup fellowship]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-23-g7HncApSIR0.md
corrections: 2
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Startup Fellowship 002: Monq | DevCon 6

## TL;DR
- Monq's Negotiation Intelligence Engine (NIE) turns a week of category-manager prep into one click by generating a supplier-specific negotiation playbook.
- Users can also ask freeform questions; the same agent picks from nine MCP tools defined by Monq.
- The Foundry architecture has four layers: data, Ontology, intelligence (a Claude agent in a Foundry compute module) and a React UI using the OSDK.
- The whole application, infrastructure and code, lives in one GitHub monorepo and is applied to Foundry through the Palantir MCP server and REST APIs.
- Four custom TypeScript analysis tools read Ontology objects, compute deterministic results and call Claude through Foundry's LLM proxy.
- Monq is onboarding production clients, starting with a major Turkish automotive manufacturer with a procurement budget of over 300 million annually.

## Outline
1. [00:00-00:17] Introduction
2. [00:17-01:45] Problem and product
   2.1 [00:17-01:00] Procurement problem and NIE user flows
   2.2 [01:00-01:45] Four-layer Foundry architecture
   2.3 [01:45-02:15] Developer workflow and infrastructure as code
3. [02:15-05:55] Demo
   3.1 [02:15-04:45] Playbook generation for Pacific Aluminum Corp
   3.2 [04:45-05:09] Playbook results
   3.3 [05:09-05:55] Follow-up question with MCP tools
4. [06:00-07:36] Takeaways and next steps

## Transcript

### [00:00-00:17] Introduction

[00:00] **Announcer:** Please welcome principal engineer at Monq, Jared Staron.

### [00:17-02:15] Problem, product and architecture

[00:17] **Jared Staron:** Good afternoon. My name is Jared Staron, and I'm here with Monq, the AI-powered procurement intelligence platform for enterprise procurement. Every year, enterprises spend over a trillion dollars through procurement, and the person negotiating a $50 million contract is often walking in with a spreadsheet and a hunch. Procurement automation tells you what you bought. Monq tells you how to win the next deal. Over the course of this fellowship, we have built our Negotiation Intelligence Engine, the AI-powered core of the Monq platform. With the NIE, what used to take a category manager a week of prep now happens in one click. The NIE is a user-facing application that enables procurement professionals to negotiate with their suppliers in two key user flows. Firstly, the user can generate a negotiation playbook for a supplier with a single click. This playbook gives them the critical information that they need to effectively negotiate based on their historical interactions with the supplier in the past. And secondly, the user can then ask freeform queries about the supplier to the AI agent. We will dig a bit more into the user experience during the demo portion in just a moment.

Powering this application is our Foundry architecture, which is made up of four key layers. Layer one is our data layer. This is where we ingest our client's raw data and transform that data into the proper shape to match our Ontology models. Layer two is our Ontology layer, where we define our core procurement domain models. Layer three is our intelligence layer, and this is where the magic happens. Here, a Claude agent, deployed via Foundry compute module, powers both the playbook generation as well as the chat interface. Finally, layer four is our user interface, deployed as a React application hosted inside Foundry. It leverages the OSDK to read the Ontology and invoke the layer three agent for both the playbook and the chat interface.

Our developer workflow follows a strictly declarative Infrastructure-as-Code approach. The entire application, including infrastructure resources as well as code logic, live in a single GitHub monorepo. This gave us version control of the entire stack, and a workflow compatible with AI-driven development with tools such as Claude Code and Cursor. Changes that we made to the application stack are applied to Foundry using the Palantir MCP server along with the Palantir REST APIs.

### [02:15-05:55] Demo

[02:15] **Jared Staron:** Let me show you what this looks like in practice. If we can have the demo. Let's say you're a procurement professional, and you have a negotiation coming up with a supplier you know, and you want to understand how best to engage with them during an upcoming negotiation. So, I'll pick a supplier, in this case, we'll pick Pacific Aluminum Corp. The app pulls in the current contract context, so you will see the current contract that I have with this supplier. One click and the agent gets to work generating our playbook. To generate the playbook, the agent kicks off four custom-built analysis tools that we have built. Each one looks at a different dimension of the negotiation, but they all share the same shape. A TypeScript module inside the agent that reads objects from the Ontology, computes the relevant deterministic calculation, and calls Claude through Foundry's LLM proxy for the interpretation and to present the data to the user. That's a supplier-specific negotiation strategy, concession sequencing, leverage points, predicting counter moves generated from this company's own history and market data in 30 seconds.

[04:12] **Jared Staron:** As this is generating it's worth emphasizing that everything you're seeing is grounded in the customer's own procurement data. The AI isn't producing generic negotiation advice. It is combining deterministic analysis with enterprise context from the Ontology to generate recommendations that are specific, explainable, and actionable.

[04:32] **Jared Staron:** The goal isn't to replace procurement professionals. It's to give them the information that they need to walk into every negotiation better prepared and with greater confidence.

[04:45] **Jared Staron:** So here's the result. As we click through the various tabs, we can see the pieces of the data that will help the procurement professional be fully informed going into the negotiation. For example, if you look under strategy, concession plan, you will see a sequence of if-then scenarios that help you understand how the supplier may react to various negotiation tactics.

[05:09] **Jared Staron:** Let's say we have a follow-up question. For example, show me the last three deals with this supplier. The same agent can pick from nine different MCP tools that we have defined and attempt to answer the question asked using these tools. In this case, the agent has access to all of our Ontology objects, so it can create a custom query based on our prompt to find the relevant data and provide an answer to our question.

[05:34] **Jared Staron:** The interesting part is that the agent isn't following a predefined workflow here. Based on the user's questions, it reasons about which combination of tools is required, executes them, incorporates intermediate results into its context, and only then generates a response. So we can here see that we have pulled the last three contracts for the supplier.

[05:55] **Jared Staron:** If we can go back to the slides.

### [06:00-07:36] Takeaways and next steps

[06:00] **Jared Staron:** So a few key takeaways from our experience building in the Foundry ecosystem. Firstly, the Ontology layer was truly foundational. Every downstream surface, our analysis tools, our AI agent, the frontend application, all read from one centralized semantic model, and it is this streamlined approach that enables us to easily integrate new customers with various and numerous upstream data sources both efficiently and smoothly.

[06:23] **Jared Staron:** Secondly, with Foundry we were able to implement every level of our application stack in an integrated and seamless developer ecosystem, which was a huge win for us.

[06:33] **Jared Staron:** And lastly, we leaned heavily on Palantir's MCP and REST surfaces configuring almost everything declaratively from a single repo. Having this AI-native tooling was critical for our development workflows.

[06:48] **Jared Staron:** As far as next steps, we are currently in the process of onboarding our production clients, starting with a major Turkish automotive manufacturer with an annual procurement budget of over 300 million annually.

[06:59] **Jared Staron:** We are continuing to refine our infrastructure as code approach and look forward to collaborating with the product teams here at Palantir to implement some of their exciting new IaC product offerings.

[07:12] **Jared Staron:** Procurement is a trillion dollar industry that still negotiates on instinct. We're giving it intelligence, and we're building it on Foundry. If you're ready to stop negotiating on instinct, please go to monq.io and book a session with us. Let's change the rules of your game, of the game in your favor. Thank you very much.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Annual enterprise spend through procurement | over a trillion dollars | 00:17 |
| Example contract size | $50 million | 00:17 |
| Category-manager prep time replaced | a week, now one click | 00:17 |
| Foundry architecture layers | 4 (data, Ontology, intelligence, UI) | 00:17 |
| Custom analysis tools for playbook | 4 | 02:15 |
| Playbook generation time | 30 seconds | 02:15 |
| MCP tools defined for the agent | 9 | 05:09 |
| First production client | major Turkish automotive manufacturer, procurement budget over 300 million annually (currency not stated) | 06:48 |
| Website | monq.io | 07:12 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:17 | to match our to match our ontology models | to match our Ontology models | high | Stutter and canonical capitalization |
| 02:15 | Foundry's LLM proxy | Foundry's LLM proxy | medium | Kept as spoken; the product name for this feature is not confirmed elsewhere in the file |
