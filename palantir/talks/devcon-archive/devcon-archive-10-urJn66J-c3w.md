---
event: devcon-archive
index: 10
video_id: urJn66J-c3w
title: "Applied AI: Scaling AI Workflows and Task Execution with AIP"
url: https://www.youtube.com/watch?v=urJn66J-c3w
duration: 7:57
session_type: keynote
speakers:
  - name: Philip Kingston
    role: Applied AI
products: [AIP, Foundry, Pipeline Builder, OSDK, Code Workspaces, Ontology]
organizations: [Applied AI, Opus.com]
summary: Philip Kingston of Applied AI describes using AIP for Opus.com, a layer on the AIP workflow execution layer that replaces or augments outsourced back-office providers. He shows a workflow intention capture demo built in 8 hours, a hospital medical coding workflow built in Pipeline Builder by non-technical experts, and execution transparency. He closes with work-graph research that uses Code Workspaces to back-test new models on production data.
keywords: [applied ai, opus.com, aip, workflow execution, work graph, osdk, pipeline builder, medical coding, business process outsourcing, workflow intention capture, code workspaces, model inference]
source: palantir/raw/talks/devcon-archive/devcon-archive-10-urJn66J-c3w.md
corrections: 16
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Applied AI: Scaling AI Workflows and Task Execution with AIP

## TL;DR
- Applied AI built Opus.com on top of the AIP workflow execution layer to replace or augment back-office providers that receive an input file and return an output file.
- Model inference and data, including datasets used for RAG, are stored inside the Foundry AIP ecosystem for secure inference.
- The services-contract reading and workflow intention ingestion was built in 8 hours; the real platform launches in Q1 next year.
- The stated goal is the right combination of humans and AI that minimizes time, compute and human labor cost, not replacing humans with AI.
- A medical coding workflow, live with hospitals in a number of countries, is built in Pipeline Builder, so subject matter experts without software skills can refine it.
- Code Workspaces lets AI researchers back-test new approaches against all jobs on the production work graph; a related paper was launched on the 12th.

## Outline
1. [00:00-01:19] Introduction, Opus.com and the back-office problem
2. [01:19-03:15] Work graph architecture and workflow intention capture demo
3. [03:15-04:34] Stable model access and the medical coding use case
4. [04:34-05:52] Building the medical coding workflow in Pipeline Builder
5. [05:52-06:32] Execution transparency
6. [06:32-07:48] Workflow generation research and Code Workspaces
7. [07:48-07:57] Closing

## Transcript

### [00:00-01:19] Introduction, Opus.com and the back-office problem

[00:00] **Philip Kingston:** Good morning, builders. I'm Philip Kingston from Applied AI, from Abu Dhabi. I came in yesterday from the UAE. Pleasure to be here. We want to share this morning some of the applications we've been using AIP for over the last months. We have a new domain, which was not cheap, which we bought, which was Opus.com. It is a layer on top of the AIP workflow execution layer that was introduced earlier. What we do is we look at these back-office functions, which are typically outsourced to business process outsourcing companies offshore, where these companies typically receive an input file and then do some work, then return an output file. So these are our endpoints, and what we need to do is find the transformation that takes the input to the output at scale, so we can have rapid onboarding with enterprises looking to adopt AI and replace or augment their BPO providers. We have an architecture here. On your left, we have basically model inference and data being stored inside the Foundry AIP ecosystem. This allows us to do secure inference and not have to worry about any of the operations stuff. And for a lot of our enterprise clients, for data integrations, we like to store all of the datasets we use for RAG and other things inside the AIP infrastructure.

### [01:19-03:15] Work graph architecture and workflow intention capture demo

[01:19] **Philip Kingston:** Just drilling down on that a little bit, we're talking about datasets and media sets that we need to use to encapsulate the work graph, which is how we codify all the knowledge work tasks and the transition of state between all the things you can do with a given input document, taking the output document, to reduce the size of things, to find the most optimal workflow to get the job done. So we use Pipeline Builder, we use published queries, and a variety of other things on top of the OSDK and the media set and dataset architecture. Here is a short demo. If you go to Opus.com right now, this is an example of a workflow intention capture use case that we're using for lead generation right now. The real platform launches in Q1 next year. What this is doing is allowing someone to upload an existing services contract with their outsource provider, and we take that contract and all the scope of work details and we build a workflow from that information. Then we put human reviews in all the right places to ensure we don't have things like compounding error, or any kind of key moments where decisions are not made without the right kind of human division [?]. Our goal function there is that we don't design or have a goal function that we're going to replace humans with AI. This is the wrong goal function in our view. It's: what is the right combination of humans and AI working together to minimize a cost function of, obviously, time, compute and the human labor costs? How do we create the right fusion there that makes sense, that delivers against that customer objective? So here we're building a code repo to support that Opus.com feature I just showed you, where we need to be able to use a simple implementation in TypeScript to do some inference on an LLM in this simplified demo. It just shows how quickly we built it: in 8 hours the entire services contract reading and ingestion of that workflow intention was an 8-hour lift in total.

### [03:15-04:34] Stable model access and the medical coding use case

[03:15] **Philip Kingston:** The chat completion work is basically the same as you would get with any third-party model provider, without having to deal with all the variation that happens when you rely on third-party APIs that you don't control. So basically, for us, a huge value add is that we get state-of-the-art models without having to use them from the vendors of those models, which typically have not really institutional-grade delivery systems for their models. They do things with the right intentions, like they'll upgrade API functionality so it's better. The problem is you relied on the old way they did it last week, and then it may not work. It may not be forward compatible with the improvements that they're making. So we see the stability of the API implementations of these models as a huge feature for us, in addition to cost advantages of paying for compute, not tokens, which makes a difference at scale. Looking at workflow execution here, here's a use case we have live with hospitals in a number of countries, which is medical coding, which is taking in encounter documentation. So a patient in a hospital goes in, things happen, taking those records and producing an international standard kind of code result.

### [04:34-05:52] Building the medical coding workflow in Pipeline Builder

[04:34] **Philip Kingston:** It's simple. This is a simplified version, but there are nodes and edges here. We can build this in Pipeline Builder extremely quickly, and we focus just on the protein [?], so we don't have to worry about all the ML operations, all the handoff. These details we just don't have to worry about, and nomain [?] non-technical people can build these workflows. It allows the subject matter experts, who know a lot about medical coding but nothing about software, to basically sit here, add transformations, refine prompts, do these kinds of things. There is some tech in the document ingestion stuff which is non-trivial, but it means that we can make refinements very easily. And every hospital wealthy [?] standards are international, in theory everyone has a slightly different way of doing things, so we need to be able to branch these things out, allow different operations and calculations at the end of the process. We need to be able to adapt to whatever hospital quirks, idiosyncratic implementations, that they have. So on this back end of the process, once we have the workflow built, we can go in and make those idiosyncratic changes very, very fast.

### [05:52-06:32] Execution transparency

[05:52] **Philip Kingston:** So we like this for workflow execution of these kinds of sensitive document handling use cases. One thing that is extremely valuable here is the transparency we get on the state of each of these executions. You can see, basically in granular detail, all the stuff that's happening in your workflow, what status it's up to, and it feels very good to know you can see across the whole infrastructure and platform stack what's going on, where it's up to, diagnose any issues, forecast time, these kinds of things.

### [06:32-07:48] Workflow generation research and Code Workspaces

[06:32] **Philip Kingston:** Lastly today, we just want to talk about some state-of-the-art stuff we've been doing around the iip [?] solution. This is around this workflow generation problem, where you need to find how the input got to the output without any information. We have a fairly large work graph and large work model that we've been building over the last six months. We actually have a paper that we launched today or yesterday, the 12th, which is available if anyone wants to dig into the weeds on this. But we can use Code Workspaces to bring in models, run inference, and use them across Foundry. Again, a lot of the AI people are very computer science technical, machine learning technical, but not necessarily very good at backend MLOps, DevOps kind of stuff, so this takes all that away. They don't have to worry about it. They can see if a new approach is better than the old approach. They can play around with it on production data, on our actual production work graph, so they can backtest against all jobs. They can implement state-of-the-art, they can see if it's better, and if it is, roll it out; if it's not, drop it. This is extremely hard to do outside of the AIP framework. So yeah, this paper should be interesting to anyone looking at this sort of workflow intention capture and generation problem.

### [07:48-07:57] Closing

[07:48] **Philip Kingston:** A lot of this has been built around Palantir AIP. So thanks a lot, I appreciate it. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Speaker home base | Applied AI, Abu Dhabi (UAE) | 00:00 |
| Platform | Opus.com, a layer on the AIP workflow execution layer | 00:00 |
| Real platform launch | Q1 next year | 01:58 |
| Build time for services contract reading and workflow intention ingestion | 8 hours | 03:15 |
| Medical coding use case | Live with hospitals in a number of countries | 03:54 |
| Cost model advantage | Paying for compute, not tokens | 03:54 |
| Work graph / work model development | Over the last six months | 06:32 |
| Paper launch | Launched today or yesterday, the 12th | 06:32 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:00 | op.cit | Opus.com | medium | Video description names Opus.com as the platform; ASR rendered the domain as 'op.cit' |
| 01:58 | op. | Opus.com | medium | Same domain, truncated by ASR; matches description |
| 03:00 | op. feature | Opus.com feature | medium | Same domain, truncated by ASR; matches description |
| 00:39 | boo providers | BPO providers | medium | Context: business process outsourcing companies |
| 01:19 | the a infrastructure | the AIP infrastructure | medium | Dropped letters in ASR; context is AIP ecosystem |
| 01:19 | Rag | RAG | high | Acronym |
| 01:19 | osdk | OSDK | high | Product name |
| 01:19 | media sets / Mediaset | media sets | medium | Description says 'Mediaset'; talk says media sets (Foundry media sets) |
| 04:15 | counter documentation | encounter documentation | medium | Medical coding context (patient encounters) |
| 05:52 | code workspace | Code Workspaces | high | Canonical product name |
| 07:48 | P AIP | Palantir AIP | medium | Context: closing thanks, Palantir named for AIP |
| 02:39 | human human division | human division [?] | low | Intended word unclear (possibly 'supervision' or 'decision'); kept raw with [?] |
| 04:34 | protein | protein [?] | low | Likely a different word (possibly 'pipeline'); kept raw with [?] |
| 04:34 | nomain | nomain [?] | low | Unclear; kept raw with [?] |
| 05:13 | wealthy | wealthy [?] | low | Unclear; kept raw with [?] |
| 06:32 | iip | iip [?] | low | Possibly AIP; not certain, kept raw with [?] |
