---
event: aipcon11
index: 6
video_id: L4cV0iYYMX4
title: "Sovereign Mission Autonomy at the Edge | Ondas Sentinel at AIPCon 11"
url: https://www.youtube.com/watch?v=L4cV0iYYMX4
duration: 8:51
session_type: customer-talk
speakers:
  - name: Ryan Hartman
    role: CEO and president of Ondas Sentinel
  - name: Unknown speaker 1
products: [Palantir, Ontology, Embedded Ontology, Apollo]
organizations: [Ondas Sentinel]
summary: Ryan Hartman of Ondas Sentinel describes how Palantir grew from one flight-planning workflow into the operating system of Ondas, built on a common connected Ontology across corporate development, post merger integration, CRM, leases, insurance and ERPs. He says this cut integration time from the typical 12 to 24 months to about three months. He then presents SkyWeaver, a mission autonomy layer for stratospheric, UAS and edge assets that uses the Embedded Ontology and decision packets. A maritime tip-off example shows retasking, detection, triage and asset tasking, and operator reviews feed model post-training and redeployment to the edge through Apollo.
keywords: [ondas, skywever, skyweaver, mission autonomy, ontology, embedded ontology, edge computing, isr, stratospheric balloon, decision packet, post merger integration, sovereign ai, apollo, model fine-tuning]
source: palantir/raw/talks/aipcon11/aipcon11-06-L4cV0iYYMX4.md
corrections: 14
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Sovereign Mission Autonomy at the Edge | Ondas Sentinel at AIPCon 11

## TL;DR
- Six months after AIPCon 9, Ondas says Palantir has grown from one flight planning workflow into the bedrock of its operating system. [00:44]
- Palantir workflows at Ondas now cover corporate development, post merger integration, CRM, leases and insurance, and ERP connections, all on one connected Ontology. [00:44]
- Ondas states the typical 12 to 24 month benchmark for integrating businesses was reduced to approximately three months. [01:59]
- SkyWeaver provides unified mission autonomy for multi-domain ISR, running at the edge and storing decision packets on the Embedded Ontology. [02:37]
- In the shown mission, a tip-off about boats in the Gulf of Tonkin led to retasking, computer vision detection, triage and selection of a long endurance asset. [04:14]
- Operator reviews and evaluated tool calls are used to post-train models, which are benchmarked and pushed back to the edge through Apollo. [06:53]

## Outline
1. [00:05-00:44] Welcome and AIPCon 9 recap
2. [00:44-02:37] Connected Ontology across Ondas business workflows
3. [02:37-04:14] Introduction to SkyWeaver
4. [04:14-06:53] Real-world mission execution
5. [06:53-08:51] Compounding intelligence

## Transcript
### [00:05-00:44] Welcome and AIPCon 9 recap

[00:05] **Unknown speaker 1:** Please welcome CEO and president of Ondas Sentinel, Ryan Hartman.

[00:12] **Ryan Hartman:** I guess it's my honor to welcome us to the afternoon. It's great to be back at AIPCon. Six months ago at AIPCon 9, I shared how we were using Palantir to cut stratospheric mission planning from weeks to minutes. That was one platform running one asset. We've since started exploring how we could compound on that same foundation to scale across not just additional mission domains but also inward transforming the operations of our own business.

### [00:44-02:37] Connected Ontology across Ondas business workflows

[00:44] **Ryan Hartman:** That transformation has become core to building on us [?]. And today I'm excited to share our progress. Since AIPCon 9, Palantir has expanded from one flight planning workflow to being the bedrock of our operating system at Ondas. Expanding first across Ondas's core workflows, our collaboration with Palantir has grown to govern our corporate development, post merger integration, workflows, CRM, managing our leases and insurance, and connecting our ERPs. Every workflow is built on a common connected Ontology. It holds the assets, the companies, the policies, financials, decisions and operations in one continuously compounding model of the business. Data, logic, and action brought together not just to enhance visibility but to inform and rapidly accelerate decisions. When [?] acquires a company, its data and processes join the operating picture. In policy work, teams can compare the source documents, inspect the differences, and decide what the combined policy should say. Finance and operations work from the same current workflow of the business.

That is what changes the pace of integration. The traditional benchmark for integrating businesses is typically 12 to 24 months. Within our workflows and processes built on this connected Ontology [?] has reduced that timeline to approximately three months. The value is in the connections between workflows. Each new workflow adds context to the Ontology so that the next team starts with more of a business view than they had before. Our knowledge compounds with every decision and our ability to deliver new capabilities continuously accelerates.

### [02:37-04:14] Introduction to SkyWeaver

[02:37] **Ryan Hartman:** The acceleration we've seen across internal operations extends to our operations in the field. We're already in a new era of mission operations compared to where we were in March. And the core of that new era is SkyWeaver. SkyWeaver takes advancements in platform autonomy across all of Ondas's fleet and extends those capabilities into unified mission autonomy for multi-domain intelligence, surveillance and reconnaissance known as ISR. So picture it. A stratospheric balloon or long endurance unmanned aircraft can now operate themselves but built on our Ontology. What SkyWeaver provides is the connective intelligence layer that orchestrates those assets against the mission set autonomously, agnostic to disruptions from disconnected and contested environments by bringing compute directly to the edge. Mission sets that previously took hours of manual work can be distilled into minutes, providing detailed and holistic decision packets for the human on the loop.

After periods of disconnection, SkyWeaver takes all of the mission critical decision data in the form of a decision packet stored on the Embedded Ontology and syncs the data back to an operator. What follows is the evidence, the accumulated traces that trace it back to every action and decision that SkyWeaver took, bringing in the context needed for an operator to gauge and evaluate SkyWeaver's actions.

### [04:14-06:53] Real-world mission execution

[04:14] **Ryan Hartman:** In this particular mission set that I'll share, natural language commands from an operator reshape the mission. The decision packet highlights how the mission was retasked, the detection and triage done at the edge, and then how assets were tasked for recon. Earlier, an operator passed a secure tip off shown here in red. High-speed boats were moving along the Vietnam China border in the Gulf of Tonkin.

The operator suspects that they may be involved in an illegal fishing operation. SkyWeaver's retasking agent gets to work at this. Built and tuned on the learnings of previous mission sets, SkyWeaver quickly is able to parse the tip off into action. SkyWeaver brings in context through the Embedded Ontology for assets in the mission set and the current mission status, aggregating that data directly on the edge. Higher compute tasks such as advanced stratospheric rerouting or near-term weather forecasting are offboarded to a higher compute node and brought back to the edge. SkyWeaver takes all of that data to develop an action, the new mission plan rerouting assets to the new area of interest. Once rerouted the new mission kicks into life. The stratospheric balloon over the area of interest uses a specialized maritime computer vision detection model ting [?] high-fidelity wide area imagery into detections in a matter of seconds.

High confidence detections are then actioned by SkyWeaver with automated gimbal control locking onto the potential threat while simultaneously engaging the onboard AIS transponder and the other sensors to check for radio frequencies emitted from the vessel. SkyWeaver fuses this data at the edge to infer a decision, in this case that the threat is likely real. But a closer evaluation is needed to improve confidence in the decision packet.

SkyWeaver's asset tasking agent now answers a practical question. Which asset should perform the reconnaissance? SkyWeaver now evaluates against its mesh, pulling live asset data directly from across the fleet to establish the best asset to task. The agent evaluates the availability of those assets, the remaining endurance, weather patterns in the area and their suitability for reconnaissance to infer the best asset for the job. In this case, a long endurance ultra [?].

### [06:53-08:51] Compounding intelligence

[06:53] **Ryan Hartman:** The packet now shows the full sequence, mission retasking, detection and triage, and asset tasking. The record connects each stage to the next decision. Behind the decision packet, however, is the vast amount of data, logic, and actions that led to that decision. This data syncs back to the Ontology, where an operator's review of the decision is used to benchmark and evaluate SkyWeaver's performance.

Tool calls and inferences are evaluated for correctness and relevance to post-train our models to ensure that models [?] and for both more quickly and more accurately while retaining a low-MP [?] compute footprint suitable for the edge. Fine-tuned models are then benchmarked against representative mission scenarios before being pushed back to the edge for the next mission through Apollo.

This is a complex sprawling architecture that shapes to the needs of our mission rather than us having to shape our ambition to the software. Our partnership with Palantir has uniquely enabled us to deliver this at pace. Six months ago, we showed one use case turning weeks of stratospheric mission planning into minutes. Today, that capability sits inside an operating system for the entire business.

[08:18] The same system supports M&A, policy, finance, and operations. Then coordinates stratospheric and UAS assets in the field. Each mission sends new information back into the system. This is sovereign AI models built on your data, your decisions, your operating logic, and your infrastructure. Each mission compounds, improving what comes next. This is Ondas. Thank you.

## Key facts
| Fact | Value | Time |
| --- | --- | --- |
| Previous AIPCon appearance | AIPCon 9, six months earlier | 00:12 |
| Earlier result | Stratospheric mission planning cut from weeks to minutes | 00:12 |
| Workflows now governed with Palantir | Corporate development, post merger integration, CRM, leases and insurance, ERPs | 00:44 |
| Typical integration benchmark | 12 to 24 months | 01:59 |
| Integration timeline at Ondas | Approximately three months | 01:59 |
| Mission set preparation | Hours of manual work distilled into minutes | 02:37 |
| Example tip-off | High-speed boats along the Vietnam China border in the Gulf of Tonkin, suspected illegal fishing | 04:14 |
| Detection speed | Wide area imagery into detections in a matter of seconds | 05:19 |
| Asset selected | A long endurance ultra [?] | 06:17 |
| Model deployment path | Fine-tuned models benchmarked, then pushed to the edge through Apollo | 07:22 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
| --- | --- | --- | --- | --- |
| 00:05 | Andas Sentinel | Ondas Sentinel | high | Company name from the video title; speech-recognition error |
| 00:05 | Palunteer / Palunteer (all occurrences) | Palantir | high | Product/company name misrecognized; context and title |
| 00:44 | ONDOS / Andas | Ondas | high | Company name per title and description |
| 02:37 | Skywever / Skywever's | SkyWeaver / SkyWeaver's | high | Product name spelled "SkyWeaver" in the video description |
| 04:14 | Gulf of Tonkan | Gulf of Tonkin | high | Geography: Vietnam China border, Gulf of Tonkin |
| 07:22 | post-rain | post-train | medium | Context: tool calls evaluated to post-train the models |
| 08:18 | This is on | This is Ondas | medium | Closing line with company name; recognition error |
| 00:44 | building on us | building on us [?] | low | Unclear phrase; raw wording kept |
| 00:44 | When acquires a company | When [?] acquires a company | low | Subject missing in the captions; not guessed |
| 01:59 | built on this connected ontology and has reduced | built on this connected Ontology [?] has reduced | low | Garbled sentence; raw wording kept |
| 05:19 | ting highfidelity | ting [?] high-fidelity | low | Unrecognized word, possibly "turning"; not guessed |
| 06:53 | a long endurance ultra | a long endurance ultra [?] | low | Possible truncated aircraft name; not guessed |
| 07:22 | ensure that models and for both | ensure that models [?] and for both | low | Garbled phrase; raw wording kept |
| 07:22 | lowMP | low-MP [?] | low | Unclear term; raw wording kept |
