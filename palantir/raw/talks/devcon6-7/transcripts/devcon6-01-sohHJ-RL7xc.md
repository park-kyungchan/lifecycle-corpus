# Agents That Do Real Work | Hype Reel | DevCon 6

- **Event**: `devcon6` (#1)
- **URL**: https://www.youtube.com/watch?v=sohHJ-RL7xc
- **Duration**: `4:08` (`248`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=1`, `input_tokens=22582`, `output_tokens=1006`)

---

Here is the verbatim transcript of the video:

- [00:06] If you want to build agents that are doing real work, this means that we need to be able to understand their work and build trust before increasing their autonomy. Agents go through all of these complex series of interactions. Failures from model APIs or external systems can leave an agent process in an incomplete state. And this is doubly true with agents that can span not just minutes, but hours, days, or weeks. Today, we're launching the Agent Stack, a set of products to help you build production agents with the lessons that we've learned built-in.
- [00:40] The bottleneck for an agent's usefulness today is often not intelligence, it is trust. Making agents trustworthy enough to put into production is a problem we've been solving at Palantir for years now, and we've codified a lot of those learnings into our new product called Orchestrator. The same foundational primitives of suspension, durability, and isolation can be used to take any high-stakes agent and make it something you can trust with real-world data, with real-world customers, and real-world consequences.
- [01:08] We got a handful of black box agents right now that just kind of run behind the scenes. It's uh, "trust, but verify." And, um, the orchestrator, that's just going to make things easier. Helios Network or anything like that, the, the persistence is, of the statement scenes, really important.
- [01:23] Agents aren't one shade. I'm going to talk about our new Agent Engine and our new Agent SDK. Agent Engine is the API and runtime layer that hosts and runs our agent primitives. And the Agent SDK helps you easily build agents that run on top. This will make it extremely easy for anyone in your organization to define complex agents.
- [01:49] The Orchestrator and Agent Engine is what I'm really excited about, and I think it's going to help us to be able to orchestrate between the humans and the AIs, but now we can do it in a in an interactive fashion, whether human can uh, correct the AI. It's much better workflow for us.
- [02:05] We often find ourselves asking, "Is the agent correct?" We want to know, is it performant? Is it being efficient? Is that using too much compute?
- [02:13] I'm extremely excited to launch AIP Evolve, which is our new product for the agentic optimization. It can take any of your AI systems, and it will deploy teams of agents against those to optimize any objective that you have to make your AI systems better. Ultimately, what Evolve was able to deliver here: it was able to cut latency by 60 to 90%.
- [02:32] I actually got to try out, uh, letting AIP Evolve evaluate the accuracy of my text extraction, feeding AIP Evolve a complete session context with how the project started, what's the business use case, what's the proposed flow, you generated all this, can we improve upon it?
- [02:50] Now I want to talk about the experience that underlines all of this, which is the developer experience. That's what we call the SuperRepo. By condensing this entire stack, you'll be able to define future automations and agents, you'll be able to build pipelines. Um, anything that you can do in the platform should be defined through the SuperRepo.
- [03:06] Biggest tool that helped us get off the ground was SuperRepo. We're able to kind of set the whole stack from the ontology layer up to the front-end, the 14 Foundry, super fast.
- [03:14] We actually solved a problem in the maritime industry. Both our AI agents in here are built on the brand new, um, agent engine stack. The military ship has a UI to where they can go in, review the alerts. If for some reason they can't respond, they can hit "reject." The Agent Engine triggers that back and it automatically starts reprioritizing and rerouting ships. The last piece is just compounding ontology that we have. The two AI agent engines, you can see the table Q models and The idea here for compounding ontology is to start expanding it to other views. So, it's a one big human factor to agent loop.
- [03:47] It's an incredible honor to experience this evolution across the tech industry and seeing how we build together on the platform into the future.
