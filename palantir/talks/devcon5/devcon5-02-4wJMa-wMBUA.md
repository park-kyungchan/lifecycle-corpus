---
event: devcon5
index: 2
video_id: 4wJMa-wMBUA
title: Akshay Krishnaswamy Opening Remarks | DevCon 5
url: https://www.youtube.com/watch?v=4wJMa-wMBUA
duration: 6:50
session_type: keynote
speakers:
  - name: Akshay Krishnaswamy
products: [Ontology]
organizations: []
summary: Akshay Krishnaswamy opens DevCon 5, the fifth DevCon in about 15 months, by describing the human-computer symbiosis seen with coding agents and asking how to get the same leverage across enterprise operations. He argues that vibe-coded point applications do not compound, and that agents need an encoded decision space, secure sandboxed evolution and simulation of real-world consequences, which is the role of the Ontology. He calls for agent-composable integration, flexible orchestration and validation anchored in real operations, and closes on human-agent teaming that produces "alpha" rather than "beta".
keywords: [opening remarks, coding agents, human-agent teaming, ontology, decision space, simulation, orchestration, validation, forward-deployed engineering, vibe coding, compounding value, tribal knowledge]
source: palantir/raw/talks/devcon5/transcripts/devcon5-02-4wJMa-wMBUA.md
corrections: 5
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Akshay Krishnaswamy Opening Remarks | DevCon 5

## TL;DR
- This is the fifth DevCon in about 15 months.
- Coding agents show three traits: high-bandwidth context transmission over shared mutable state, clear validation criteria, and feedback-driven optimization.
- Vibe-coded point applications do not compound or honor the complexity of operational domains; the maximalist vision is applications, agents and automations that produce compounding value.
- Agents must be able to propose, review and merge changes in sandboxes at machine speed, with full auditing and guardrails, and to simulate real-world consequences, which calls for the Ontology.
- Integration, orchestration and validation must each be rebuilt to be composable by agents, runtime-flexible and anchored in real operations.
- Automating only what exists today produces "beta"; AI should produce "alpha" built on tribal knowledge.

## Outline
1. [00:00-01:16] Momentum and human-computer symbiosis with coding agents
2. [01:16-02:16] Applying coding leverage to the enterprise
   2.1 [01:16-01:55] The straw man: vibe coding and point applications
   2.2 [01:55-02:16] The maximalist vision: compounding value
3. [02:16-03:59] Encoding and evolving the decision space
4. [03:59-04:21] Simulation of consequences
5. [04:21-05:19] The Ontology and what must change (integration, orchestration, validation)
6. [05:19-06:37] The ever-shifting frontier, alpha versus beta, and closing

## Transcript

### [00:00-01:16] Momentum and human-computer symbiosis with coding agents
[00:00] **Akshay Krishnaswamy:** Hey, everybody. Thanks for coming. We're excited to see everybody here with us today. As Anurag said, this is our fifth DevCon in about 15 months, and the momentum is palpable, I think, not just here, but across the industry. There are new models getting released faster than ever. There seem to be new agentic frameworks by the day, whether it's the Gastowns, or the Ralph Wiggums, or the OpenClaws, whatever you're running at home on your Mac Studio.

[00:27] And I think we are authentically seeing a new form of human-computer symbiosis with coding agents. If you've used the latest generation, I think you all feel it. There's something qualitatively distinct about this. And I think it hinges on three things in general, but broader criteria, too. One is that with a developer and a set of coding agents, you have high-bandwidth transmission of context atop a shared mutable state between the developer and the agents they're working with. You also have clear validation criteria, whether through structured phasing or through post-hoc analysis. And then you also have this idea of feedback-driven optimization through prompt refinement and agent definitions. And I think the provocative question is, okay, how do I take that leverage I feel with coding and translate that to my operations?

### [01:16-02:16] Applying coding leverage to the enterprise
[01:16] How do I get the same leverage in the enterprise that I get in my development environment? How do I treat the enterprise like code, in a sense? What does that infrastructure have to look like? And I think the naive version, the straw man version, is just to extrapolate out the basic motif: vibe coding as we do, and generating a bunch of point applications and visualizations, [01:36] which maybe solve point problems or ad hoc analysis, but which don't compound, and which don't honor the complexity of operational domains, and as a result, don't produce decision advantage or operational impact. And so things end up lingering on the periphery of true value, kind of like dashboards or point SaaS solutions.

[01:55] In contrast, with a maximalist vision, we have the rapid development of applications, agents, and automations that produce compounding value. We have agents that we're building get more valuable and more capable over time. We actually amplify the expertise of our human operators, as well, and they become more capable over time, as well.

### [02:16-03:59] Encoding and evolving the decision space
[02:16] And we're working, critically, to maximize the bandwidth between humans and agents, to encode tribal knowledge, and to distill and scale feedback-driven learning. So much of this goes beyond just the nature of the LLM or any model you choose in particular. It's the iterative tradecraft, as you'll hear today, about how to decompose the problem, how to wield chained agents and subagents, how to configure the overall operating system to deliver on the outcome.

[02:41] Concretely, this means we need the ability to continuously encode the decision space we're working in at maximum fidelity: the vast and fragmented sources of data that paint a real-time picture of the operational world, the reasoning and logic elements we use to calculate and determine actions, the process and workflow definitions that define how actions can be performed, [03:01] and of course, the security and governance capabilities, which must apply to both humans and agents alike. And we're seeing that humans can help bootstrap these integrations, but ultimately now, AI labor, agents, can drive the bulk of this work, which humans oversee. Moreover, we need the ability to evolve a given decision space securely over time. [03:22] In the same way that humans can propose changes to semantic structures, processes, or entire applications, fleets of agents need to be able to securely do the same in sandbox structures, proposing, reviewing, and merging new context and new outputs at machine speed, but with a full-fidelity representation of the enterprise as their grounding mechanism, [03:39] and with full auditing and granular guardrails around everything they're doing.

### [03:59-04:21] Simulation of consequences
[03:39] And beyond even that, within a given version of a decision space we've built, we need to be able to simulate real-world consequences: the consequences of acting upon data, choosing different logic, or coordinating specific actions. [03:59] This goes far beyond code commits or atomic transactions; it's the simulation of complex and cascading decisions. [04:05] And when working in the context where many of you live, whether that's in energy production, or medical contexts, or military domains, or the manufacturing floor, this stuff is simply non-negotiable. [04:14] Every decision carries actual opportunity and actual risk. [04:19] In other words, we need the Ontology.

### [04:21-05:19] The Ontology and what must change
[04:21] And the shape of the Ontology system and the surrounding infrastructure is radically evolving to power human-agent teaming for builders working in these critical domains. [04:30] Integration must move beyond the historic requirements of the modern data stack or ETL tools. Every data connection, every streaming or batch transformation, every health check must be composable by agents and must leverage foundational lineage, observability, and security. [04:45] Orchestration must move beyond static definitions and processes that are chained to a particular runtime. Different agentic loops will require different underlying architectures and must be able to dynamically leverage different engines, tool sets, and interfaces, which all stay anchored in common security and compliance. [05:01] Validation must be far more than a set of shallow checks that are performed post hoc. The criteria for success need to be anchored in real-world operations, and continuous feedback from decisions being taken by humans and agents, and the full context of where and how particular actions are being taken.

### [05:19-06:37] The ever-shifting frontier and closing
[05:19] Now, just taking a step back, all of this matters because, as builders who are working in the crucibles of the world's most important institutions and industries, you are faced with an ever-shifting frontier. [05:29] I think some people fantasize about this hermetic reality where all work is simply solved, all work is simply automated, but if you're working within one of the contexts that many of you work in, you know the only constant is change. Demands on you are always changing, the environment is always changing, your competition is always changing. [05:47] To simply automate away what exists today, in financial terms, is to produce "beta", the same kind of output that everybody else will produce in some form. You need AI to produce "alpha": distinct value that builds around your tribal knowledge and your unique advantages. [06:02] And that requires human-agent teaming at ever-increasing bandwidth to navigate an ever-changing frontier.

[06:09] And if we zoom all the way out and think about the grand arc of this revolution and the ethos of forward-deployed engineering that's now universally accepted as the de facto way of building in the AI era, bluntly put, you need maximum leverage: [06:23] to swarm at problems as fast as possible with human-agent teams, [06:26] to metabolize learnings and iterate on new problems at machine speed, [06:32] and to fuel a compounding intelligence core that is shared across all the outcomes you're pursuing, [06:37] not a set of markdown files, not a denatured context graph, but the encoded intelligence that is yours, which empowers all reasoning entities, whether human or agent, building now and into the future.

## Key facts
| Fact | Value | Time |
|---|---|---|
| DevCon cadence | Fifth DevCon in about 15 months | 00:00 |
| Properties of coding-agent work | High-bandwidth context over shared mutable state; clear validation criteria; feedback-driven optimization | 00:27 |
| Domains named as non-negotiable for simulation | Energy production, medical, military, manufacturing floor | 04:05 |
| Framing | Automating only the present yields "beta"; AI should yield "alpha" | 05:47 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:00 | Gastowns, Ralph Wiggums, OpenClaws | Gastowns, Ralph Wiggums, OpenClaws | medium | Informal agent-framework names kept as heard (Gas Town, Ralph Wiggum loop, OpenClaw are likely referents) |
| 04:19 | The Ontology | the Ontology | high | Canonical product term |
| 00:00 | Anurag | Anurag | low | Previous speaker's name, spelling unverified |
| 05:47 | "beta" / "alpha" | "beta" / "alpha" | high | Finance terms, quotation marks as in source |
| 00:00 | raw wrapper sentence ("verbatim transcript ... [00:00] to [04:00]") | removed | high | Wrapper artifact; overlap lines at 03:39-03:59 appeared twice and were merged |
