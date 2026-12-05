---
event: devcon6
index: 14
video_id: QILBZl9XUmc
title: "Feature Release: Code Execution for AIP Agents"
url: https://www.youtube.com/watch?v=QILBZl9XUmc
duration: 1:03
session_type: feature-release
speakers:
  - name: Krish
    role: Agent Infra team, Palantir
products: [AIP, Chatbot Studio, AIP Analyst, OSDK]
organizations: []
summary: Krish from the Agent Infra team presents agentic code execution infrastructure, a shared sandbox where agents run code and iterate on files. It was built after nearly every agent on Chatbot Studio needed code execution. AIP Analyst already uses it with SQL and Python, no-code agents can use it in Chatbot Studio, and an SDK serves pro-code workflows. Custom environments with arbitrary libraries are planned through OSDK.
keywords: [code execution, sandbox, agents, chatbot studio, aip analyst, matplotlib, numpy, pptx, sdk, osdk]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-14-QILBZl9XUmc.md
corrections: 1
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Feature Release: Code Execution for AIP Agents

## TL;DR
- Agentic code execution is a sandbox where agents can run code and iterate on files to analyze data and run complex workflows.
- It was built as one shared infrastructure because nearly every agent on Chatbot Studio needed it, avoiding per-builder security, scalability and execution work.
- AIP Analyst already uses code execution with SQL and Python to generate charts with Matplotlib and NumPy.
- A Chatbot Studio agent analyzed quarterly earnings and synthesized a PowerPoint using pptx and PDF parsing.
- An SDK serves pro-code workflows, and custom environments with any libraries are coming via OSDK.

## Outline
1. [00:00-00:25] What code execution is and why a shared infra
2. [00:25-01:03] Usage today
   2.1 [00:25-00:36] AIP Analyst
   2.2 [00:36-00:48] No-code workflows in Chatbot Studio
   2.3 [00:48-01:03] SDK for pro-code workflows and what is coming

## Transcript
### [00:00-00:25] What code execution is and why a shared infra

[00:00] **Krish:** Hi, I'm Krish from the Agent Infra team, and I'll be showing the agentic code execution infra. It's basically a sandbox that spins up where agents can run code and iterate on files to analyze data and execute complex workflows. As we started building this on Chatbot Studio, we noticed that nearly every agent on the platform needed this. So instead of having each builder worrying about security, scalability, and execution, we decided to build this as one shared infra.

### [00:25-01:03] Usage today

[00:25] **Krish:** Let's see how it's used today. You can see agents in first-class apps, like AIP Analyst, already using code execution to analyze data with SQL and Python to generate charts with Matplotlib and NumPy. You can also use code execution in your no-code workflows today with Chatbot Studio. We built an agent which can interact with the file system to analyze our quarterly earnings and synthesize a PowerPoint with pptx and PDF parsing. We also built an SDK for your pro-code workflows. This agent uses code execution to clean up this large and messy data set. And soon, you will be able to create your own environments with whatever libraries you want in your own OSDK. Please try it out and let us know what you build. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Rationale | Nearly every agent on Chatbot Studio needed code execution | 00:00 |
| Existing users | AIP Analyst (SQL, Python, Matplotlib, NumPy) | 00:25 |
| No-code demo | Quarterly earnings analysis to PowerPoint via pptx and PDF parsing | 00:36 |
| Coming soon | Custom environments with chosen libraries in your own OSDK | 00:48 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:48 | create on your own environments | create your own environments | medium | Likely misheard or garbled phrase |
