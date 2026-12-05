---
event: aipcon11
index: 2
video_id: 1Zv4yxCUcsM
title: "The Operating System for Aviation Safety | FAA at AIPCon 11"
url: https://www.youtube.com/watch?v=1Zv4yxCUcsM
duration: 9:16
session_type: customer-talk
speakers:
  - name: Nick Fuller
    role: Associate Administrator for Aviation Safety Management, FAA
  - name: Unknown speaker 1
products: [Palantir, AIP, Ontology, Embedded Ontology]
organizations: [FAA, Aviation Safety Management Office (ASM)]
summary: Nick Fuller of the FAA's Aviation Safety Management organization explains how Flight Plan 2026 and the Aviation Safety Management Office aim to move the FAA from reactive to predictive safety. Safety organizations work from mission-specific workflows built on a shared Ontology on Palantir, with decisions aggregated at the ASM level. He shows AIP agents detecting a risk scenario in Houston, investigating it with analysts, and producing an operational safety model of hazards, risks and mitigations that flow to owners and into a risk matrix.
keywords: [faa, aviation safety, ontology, agentic ai, aip, safety management system, flight plan 2026, risk matrix, mitigations, predictive safety, national airspace system, human-ai teaming]
source: palantir/raw/talks/aipcon11/aipcon11-02-1Zv4yxCUcsM.md
corrections: 15
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# The Operating System for Aviation Safety | FAA at AIPCon 11

## TL;DR
- The FAA launched Flight Plan 2026 in January, an overhaul built on three pillars: safety, people, and national airspace system modernization.
- The FAA formed the Aviation Safety Management Office to lead SMS and a coordinated risk management strategy, eliminating data silos.
- Safety organizations work from mission-specific workflows built on a shared Ontology on Palantir, with decisions logged, aggregated and orchestrated at the ASM level.
- AIP engages a swarm of agents in the investigation stage, grounded in the FAA's people, process, Ontology and evidence, while humans stay responsible for evaluating the analysis.
- The output is an operational safety model of hazards, risks and mitigations; mitigations are Ontology objects that flow to the appropriate owner and into a risk matrix of severity and likelihood.

## Outline
1. [00:04-01:11] The data challenge
2. [01:11-02:19] Flight Plan 2026 and the Aviation Safety Management Office
3. [02:19-03:29] Building a unified ontology
4. [03:29-05:37] AI-powered risk detection
5. [05:37-07:28] Human-AI investigative teaming
6. [07:28-09:16] Operational safety models and the risk matrix

## Transcript
### [00:04-01:11] The data challenge

[00:04] **Unknown speaker 1:** Please welcome Associate Administrator for Aviation Safety Management of the FAA, Nick Fuller.

[00:04] **Nick Fuller:** Thank you. [applause] Good morning. As leaders, innovators, and engineers in tech, you understand that data is the ultimate truth teller. But data without context, without the ability to take action, delivers no value. Before the tragic collision in DCA in January of 2025, warning signals were there. They were scattered across the aerospace system. But no one had the tools to see the risk ahead and, importantly, act on it. The issue wasn't a lack of data. It was an inability to wield that data to drive effective, timely decisions. Decisions that impact the safety of every passenger and crew across the country. Today, I'd like to share how we're changing that. In January, the FAA launched Flight Plan 2026, a strategic, operational, organizational overhaul built on three pillars: safety, people, and national airspace system

### [01:11-02:19] Flight Plan 2026 and the Aviation Safety Management Office

[01:11] **Nick Fuller:** modernization. A modern safety management system must be a live, agile architecture that enables us to identify and spot risk proactively, connect the dots across our organization, and make decisions before there's a problem. We formed the Aviation Safety Management Office to lead SMS and a coordinated risk management strategy for our entire agency, eliminating data silos and ensuring access to agencywide data and analysis. We're moving away from a reactive posture, moving toward a predictive posture where our operating system tells us what might go wrong before it happens. Many groups across aviation have historically managed safety within its own silo, with its own data, its own metrics, and its own processes. ASM's role is to orchestrate a single national picture of safety risk across the FAA's organizations and industry. This has required a true bidirectional partnership across stakeholders. Each safety organization receives workflows that make it faster and precise, while ASM orchestrates a consolidated national

### [02:19-03:29] Building a unified ontology

[02:19] **Nick Fuller:** airspace picture. These safety organizations aren't just feeding a dashboard. The aggregation comes as a byproduct of them receiving genuine operational value themselves via decision support workflows, all built on Palantir. Delivering on this ambition meant safety organizations work from mission-specific workflows but built on a shared Ontology, one source of truth. Decisions are logged, aggregated, orchestrated at the ASM level. That shift from scattered data to an embedded ontology is what changes the game. People, process, logic, all working from the same foundation. In partnership with Palantir, ASM has integrated siloed source systems into one platform, one Ontology encompassing the data, logic, and decisions that drive our operations. This is FAA modernization and operational reform, changing how safety work gets done, not just where data is stored. ASM is the office finally positioned to carry that mandate forward. And Palantir is making it real. Today, I'd like to show you

### [03:29-05:37] AI-powered risk detection

[03:29] **Nick Fuller:** how Palantir is enabling us to combine the FAA's unique Ontology with agentic AI, scaling our safety posture by proactively drawing operators' attention to the decisions that need it most. This is the operational difference between collecting safety data and being able to act on it. Across the NAS, the system continuously evaluates safety signals and surfaces where attention is needed. Weather, event reports, air traffic control audio, alongside historical context and current actions underway. Every signal, every decision automatically monitored from every location and every state across the country. As you can imagine, replicating this work without Palantir requires hundreds of analysts to pull together multiple systems, reconcile different definitions, and manually compare trends in real time. That alone is already untenable. But when you add the downstream requirements, connecting the signals to their operational context, evidence, accountable owners, and next actions, combine this ability to monitor proactively at scale with a wider data, logic, and actions Ontology, that's the transformation I'll unlock here. Looking into a risk scenario identified in Houston, I can immediately see a recent spike in Gulf Coast airborne separation events. We can break down the pattern by asking what kind of events are driving it. Fixed wing to fixed wing, fixed wing to helicopter, or other categories. This moves the analyst from a list of events to an interpretable safety issue. This safety risk is backed by a vast array of context and relations mapped out across the Ontology, connecting the relationship between events, aircraft, facilities, people, processes, evidence, risk, and actions. Just making the scale of data available to operators is not the solution. It's enabling agentic operators to work alongside our people to scale their efforts and focus their time on insights that matter most.

### [05:37-07:28] Human-AI investigative teaming

[05:37] **Nick Fuller:** But that human-AI teaming learn [?] extends beyond just identification of a risk. AIP enables us to engage a swarm of agents in the investigation stage. This isn't just generating a summary or answering a question. These agents are working through a governed investigative process grounded in the FAA's people, process, Ontology, and the underlying evidence. On the left, we can see the investigative agent reasoning through its analysis of the risk. It is looking at where these events are occurring, the common themes they share, and what patterns may point toward a root cause. This first pass triage is important because it scales the time-consuming work of expert analysis, excuse me, analysts, without attempting to replace their judgment. The agent can gather and structure the evidence quickly. The human remains responsible for evaluating the analysis and then deciding what happens next. What's critical here is that the output isn't just text, not a report or a document, but an operational safety model. We identify the hazards. What is going wrong in these scenarios? Each hazard has associated risk. For example, a loss of separation could create a risk of a midair collision. For each risk, we can identify mitigations, the actions that reduce or eliminate the risk. Because these mitigations are represented as objects in our Ontology, they form the building blocks of downstream workflows, meaning they will tie directly into our decisions. Mitigations flow automatically to the appropriate owner. An air traffic mitigation may belong with one line of business. A pilot or operator mitigation may belong with another. Preventative actions can be staged within the right group, then executed, tracked, and monitored for their effectiveness.

### [07:28-09:16] Operational safety models and the risk matrix

[07:28] **Nick Fuller:** This was just one safety issue. And as we zoom out, we can see that every signal, event, and risk is receiving that same depth of thorough data-driven investigation. Every one of these identified issues flows into our risk matrix. Severity indicates how detrimental the outcome would be if the issue occurred. Likelihood tells us how probable it is to occur. The issues that move up and to the right require the greatest attention. With every trace captured in our Ontology, we can see how every single issue got here and what is happening to address it. Are the mitigations assigned? Are they on track? Have they been implemented? And are they effective? And of those mitigations taken into effect, are we seeing a level of risk come down? This is the operating model ASM is building. Moving from a passive report of what happened to a connected, proactive safety workflow. Palantir enables the FAA to deliver this ambition at the speed, scale, and fidelity that the mission requires. ASM can continue extending this connected operating model across the NAS, connecting more organizations, surfacing risk earlier, and turning proactive safety into a repeating operating capability. Palantir enables us to safely and securely integrate these technologies while maintaining human oversight. AI will serve as a tool to support the decision maker with enhanced intelligence. This is core to our mission of moving from reactive oversight to predictive safety, keeping America's airspace safe for every passenger, crew, and beyond. Thank you for your time today and enjoy the rest of your evening. [applause]

## Key facts
| Fact | Value | Time |
|---|---|---|
| Collision referenced | DCA, January 2025 | 00:04 |
| Flight Plan 2026 pillars | Safety, people, national airspace system modernization | 00:35 |
| Flight Plan 2026 launch | January, by the FAA | 00:35 |
| Office formed | Aviation Safety Management Office, to lead SMS | 01:11 |
| Analyst effort without Palantir | Hundreds of analysts required | 04:00 |
| Example risk scenario | Spike in Gulf Coast airborne separation events, Houston | 04:37 |
| Risk matrix axes | Severity and likelihood | 07:28 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 02:19 | Palunteer | Palantir | high | Company name misrecognized |
| 02:52 | Palunteer | Palantir | high | Company name misrecognized |
| 02:52 | Palanteer | Palantir | high | Company name misrecognized |
| 03:29 | Palunteer | Palantir | high | Company name misrecognized |
| 04:00 | Palunteer | Palantir | high | Company name misrecognized |
| 08:08 | Palunteer | Palantir | high | Company name misrecognized |
| 08:32 | Palunteer | Palantir | high | Company name misrecognized |
| 01:44 | birectional | bidirectional | high | Misspelling |
| 02:52 | operational form | operational reform | medium | Context: modernization and reform; "form" is a likely mishearing |
| 03:29 | FA's | FAA's | high | Agency name truncated |
| 03:29 | aentic AI | agentic AI | high | Misrecognized term |
| 05:08 | agenic operators | agentic operators | high | Misspelling |
| 05:37 | teaming learn | teaming learn [?] | low | Word unclear; raw wording kept |
| 07:28 | debt of thorough | depth of thorough | medium | Context suggests "depth" |
| 08:32 | technicians technologies | technologies | medium | Mishearing/stutter before "technologies" |
