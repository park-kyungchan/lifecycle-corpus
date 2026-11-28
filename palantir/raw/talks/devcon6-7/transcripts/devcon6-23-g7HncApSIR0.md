# Startup Fellowship 002: Monq | DevCon 6

- **Event**: `devcon6` (#23)
- **URL**: https://www.youtube.com/watch?v=g7HncApSIR0
- **Duration**: `7:36` (`456`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=2`, `input_tokens=42486`, `output_tokens=1652`)

---

Here is the verbatim transcript of the video segment:

[00:00] [Speaker 1]: Please welcome principal engineer at Monq, Jared Staron.

[00:17] [Jared Staron]: Good afternoon. My name is Jared Staron, and I'm here with Monq, the AI-powered procurement intelligence platform for enterprise procurement. Every year, enterprises spend over a trillion dollars through procurement, and the person negotiating a $50 million contract is often walking in with a spreadsheet and a hunch. Procurement automation tells you what you bought. Monq tells you how to win the next deal. Over the course of this fellowship, we have built our Negotiation Intelligence Engine, the AI-powered core of the Monq platform. With the NIE, what used to take a category manager a week of prep now happens in one click. The NIE is a user-facing application that enables procurement professionals to negotiate with their suppliers in two key user flows. Firstly, the user can generate a negotiation playbook for a supplier with a single click. This playbook gives them the critical information that they need to effectively negotiate based on their historical interactions with the supplier in the past. And secondly, the user can then ask freeform queries about the supplier to the AI agent. We will dig a bit more into the user experience during the demo portion in just a moment. Powering this application is our Foundry architecture, which is made up of four key layers. Layer one is our data layer. This is where we ingest our client's raw data and transform that data into the proper shape to match our to match our ontology models. Layer two is our ontology layer, where we define our core procurement domain models. Layer three is our intelligence layer, and this is where the magic happens. Here, a Claude agent, deployed via Foundry compute module, powers both the playbook generation as well as the chat interface. Finally, layer four is our user interface, deployed as a React application hosted inside Foundry. It leverages the OSDK to read the ontology and invoke the layer three agent for both the playbook and the chat interface. Our developer workflow follows a strictly declarative Infrastructure-as-Code approach. The entire application, including infrastructure resources as well as code logic, live in a single GitHub monorepo. This gave us version control of the entire stack, and a workflow compatible with AI-driven development with tools such as Claude Code and Cursor. Changes that we made to the application stack are applied to Foundry using the Palantir MCP server along with the Palantir REST APIs. Let me show you what this looks like in practice. If we can have the demo. Let's say you're a procurement professional, and you have a negotiation coming up with a supplier you know, and you want to understand how best to engage with them during an upcoming negotiation. So, I'll pick a supplier, in this case, we'll pick Pacific Aluminum Corp. The app pulls in the current contract context, so you will see the current contract that I have with this supplier. One click and the agent gets to work generating our playbook. To generate the playbook, the agent kicks off four custom-built analysis tools that we have built. Each one looks at a different dimension of the negotiation, but they all share the same shape. A TypeScript module inside the agent that reads objects from the ontology, computes the relevant deterministic calculation, and calls Claude through Foundry's LLM proxy for the interpretation and to present the data to the user.
[03:50] and calls Claude through Foundry's LLM proxy for the interpretation and to present the data to the user.  
[04:00] That's a supplier specific negotiation strategy, concession sequencing, leverage points, predicting counter moves generated from this company's own history and market data in 30 seconds.  
[04:12] As this is generating it's worth emphasizing that everything you're seeing is grounded in the customer's own procurement data. The AI isn't producing generic negotiation advice. It is combining deterministic analysis with enterprise context from the ontology to generate recommendations that are specific,  
[04:29] explainable, and actionable.  
[04:32] The goal isn't to replace procurement professionals. It's to give them the information  
[04:37] that they need to walk into every negotiation better prepared and with greater confidence.  
[04:45] So here's the result.  
[04:47] As we click through the various tabs,  
[04:50] we can see the pieces of the data that will help the procurement professional be fully informed going into the negotiation.  
[04:57] For example, if you look under strategy,  
[05:00] concession plan, you will see a sequence of if then scenarios that help you understand how the supplier may react to various negotiation tactics.  
[05:09] Let's say we have a follow-up question.  
[05:12] For example, show me the last three deals with this supplier.  
[05:15] The same agent can pick from nine different MCP tools that we have defined and attempt to answer the question asked using these tools.  
[05:22] In this case, the agent has access to all of our ontology objects, so it can create a custom query based on our prompt to find the relevant data and provide an answer to our question.  
[05:34] The interesting part is that the agent isn't following a predefined workflow here.  
[05:38] Based on the user's questions, it reasons about which combination of tools is required, executes them, incorporates intermediate results into its context, and only then generates a response.  
[05:49] So we can here see that we have pulled the last three contracts for the supplier.  
[05:55] If we can go back to the slides.  
[06:00] So a few key takeaways from our experience building in the Foundry ecosystem.  
[06:04] Firstly, the ontology layer was truly foundational. Every downstream surface, our analysis tools, our AI agent, the frontend application, all read from one centralized semantic model, and it is this streamlined approach that enables us to easily integrate new customers with various and numerous upstream data sources both efficiently and smoothly.  
[06:23] Secondly, with Foundry we were able to implement every level of our application stack in an integrated and seamless developer ecosystem, which was a huge win for us.  
[06:33] And lastly, we leaned heavily on Palantir's MCP and REST surfaces configuring almost everything declaratively from a single repo. Having this AI native tooling was critical for our development workflows.  
[06:48] As far as next steps, we are currently in the process of onboarding our production clients, starting with a major Turkish automotive manufacturer with an annual procurement budget of over 300 million annually.  
[06:59] We are continuing to refine our infrastructure as code approach and look forward to collaborating with the product teams here at Palantir to implement some of their exciting new IaC product offerings.  
[07:12] Procurement is a trillion dollar industry that still negotiates on instinct.  
[07:16] We're giving it intelligence, and we're building it on Foundry. If you're ready to stop negotiating on instinct, please go to monq.io and book a session with us. Let's change the rules of your game, of the game in your favor. Thank you very much.
