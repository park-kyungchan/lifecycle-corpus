---
event: aipcon12
index: 3
video_id: 3-H9qNxI1Fw
title: "Deploying Open-Source Models to the Operator | Thinking Machines Lab at AIPCon 12"
url: https://www.youtube.com/watch?v=3-H9qNxI1Fw
duration: 09:01
session_type: demo
speakers:
  - name: "Erika Byun"
    role: "Member of Technical Staff, Thinking Machines Lab"
  - name: "Sid Singh"
    role: "Forward Deployed Engineer, Palantir"
products: [AIP, Ontology]
organizations: [Palantir, Thinking Machines Lab]
summary: "Thinking Machines Lab announces Inkling 2 Mini and Inkling 2 Small on Palantir AIP with Ontology-based post-training via Tinker, followed by a wildfire response demo."
keywords: [thinking machines lab, inkling 2, tinker, open-source models, fine-tuning, ontology, wildfire response]
source: palantir/raw/talks/aipcon12/aipcon12-03-3-H9qNxI1Fw.md
corrections: 0
transcript_source: gemini-video
writer_model: gemini-3-flash-preview
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Deploying Open-Source Models to the Operator | Thinking Machines Lab at AIPCon 12

## TL;DR
- Thinking Machines Lab announces Inkling 2 Mini and Inkling 2 Small on Palantir AIP with Ontology-based post-training via Tinker, followed by a wildfire response demo.

## Outline
1. [00:00-09:01] Full session transcript (audio + visual slides)

## Transcript

### [00:00-09:01] Full session

[00:00]
**Announcer:** Please welcome member of technical staff of Thinking Machines Lab, Erika Byun, and forward deployed engineer at Palantir, Sid Singh.

[00:17]
**Erika Byun:** Good morning. I'm Erika Byun, and I am a member of technical staff at Thinking Machines Labs. Starting today, all US customers can now enable Inkling 2 Mini and Inkling 2 Small on Palantir AIP, along with the ability to post-train using the ontology on our frontier-grade fine-tuning infrastructure called Tinker.

[VISUAL @ 00:14]: Palantir AIP interface showing "Palantir-provided models":
- Inkling 2 Mini: A family of reasoning models, optimized for low latency, reasoning, and tool use.
- Inkling 2 Small: A family of reasoning models, optimized for high performance, reasoning, and tool use.
- Claude 3 Sonnet & Opus
- GPT-4o & GPT-4 Turbo
- Llama 3 8B & 70B

Today, we announced a partnership with Palantir to bring our open-source models to their commercial customers. Sid is going to talk you through an important example of how these models are being put to test in the field.

[00:55]
**Sid Singh:** Good morning. I'm Sid, a forward deployed engineer here at Palantir. Wildfires are a regular concern in California. They affect air quality, disrupt businesses, and put homes at risk. Today I want to talk about what we can do before fires start to keep people safe and reduce that risk. Let's dive into Mesilla Electric, a utility company in New Mexico.

[VISUAL @ 00:55]: AIP Wildfire Response Dashboard:
- Map showing fire risk zones in red.
- Shutoff event: 12/10 05:00 -> 12/11 05:00 MST.
- Weather forecast: Wind risk 1,000.
- Exposed overhead lines:
  - Inside the risk areas: 6,382
  - Downstream: 14,428
  - Exposed: 44%
  - Territory: 3.7% of 386,5...
- Medical baseline customers: 62.

A wildfire is approaching, and we only have 48 hours to decide which of these 33 high-risk lines and devices to switch off. As shown on the screen, the ontology connects the fire weather forecast to the exposed lines, the devices that protect them, and the customers downstream.

[01:35]
Our plan sends all 33 devices to our in-house post-trained Inkling model to review and help decide which devices to shut off. Let's follow one example. Blue Grasshopper has 19 exposed lines out of 575 and over 600 customers downstream. Mesilla's model searches the ontology for previous shutoff decisions on this same breaker. The older records show a pattern.

[VISUAL @ 01:35]: AIP Map view for "Blue Grasshopper 4600 - #1":
- 19 of 575 exposed lines.
- 618 customers downstream.
- Risk score: 0.68.
- Model Reasoning: "The utility's policy is to de-energize any device that has more than 10% of its lines exposed... even when very few lines were exposed, officers shut it off because our team can't patrol the canyon overnight."

Even when very few lines were exposed, officers shut it off because our team can't patrol the canyon overnight. The model then assesses which other devices to consider. The trace shows what it queried and what came back, including the timestamps. Mesilla's AIP agent can cite its own historical decisions and patrols and inform new decisions in real time.

[02:22]
Inkling recommends de-energizing this device. On the bottom right, the card flags uncertainty. So as the officer on duty, I can check the cited events before deciding. And by the time scoring finishes, our workbench has a comprehensive assessment for every device in the plan.

[VISUAL @ 02:22]: AIP Review Queue:
- List of protective devices (e.g., Blue Grasshopper, Red Harvester, Green Mantis).
- Status: Not reviewed, Approved, or Flagged.
- Risk scores and model recommendations (De-energize vs. Keep Energized).

I'll go ahead and approve this one and explain why. The confirmation ties the decision to the person who made it, logging the time and the reason. And on the right, the review queue surfaces 10 cases for closer attention. In this case, I'll send the remaining reviews to my team, and now my officers work in parallel to confirm each agent's reasoning.

[03:00]
In this workflow screen, I can follow the objects from scoring to officer decisions to the notification system. Our plan now calls for 30 devices to shut off and three to stay on. Let's go ahead and notify all our customers who need to hear from Mesilla as their utility provider.

[VISUAL @ 03:00]: AIP Workflow Graph:
- Nodes: Wildfire Event -> 2024 Event Plan -> 33 Devices -> Scoring -> 10 Flagged -> 23 Officers -> Notification System.
- Notification status: 0 of 33 sent.

Now watch the notifications cascade by risk area. The same ontology links that informed the plan now tell the system who needs advanced notice, who needs positive contact, and which critical facilities need a call. Once notices are delivered, we advance to the start of the shutoff window.

[03:33]
On the map, green devices remain energized and red ones are turned off. And the execution graph on the right follows the approved decisions to the devices and the exposed lines. Our audit log below saves the switch for each device, so Mesilla can see which parts of the plan actually ran.

[03:51]
And this is the ontology behind the screens we just saw. The event, the plan, the device, and the customer impact are all interlinked. The officer's actions write back to a decision object, which is retrieved and learned from every single time we make a new decision.

[VISUAL @ 03:51]: Thinking Machines Ontology Diagram:
- Complex node-link diagram showing relationships between:
  - [PSPS] Event
  - [PSPS] Event Plan
  - [PSPS] De-energization Decision
  - [PSPS] Device
  - [PSPS] Line
  - [PSPS] Customer
  - [PSPS] Critical Facility
  - [PSPS] Patrol Finding
  - [PSPS] Weather Forecast

Each event links to one device. We know when the facts were available, when our model scored the case, when our officer decided, and when our patrol findings arrived. The ontology also links the tools, rollouts, runs, and evaluations which produced our custom Inkling. Mesilla can define the exact decision we want help with. The ontology already has a trace of how officers are making these decisions, immediately giving us the task to train on and data to test the result.

[04:35]
With ontology, you can identify the right problems with the right data. With Tinker on AIP, you can train your own models at scale. And with both, you can teach your models to reason with expertise. I'll hand it over to Erika to show how the data in the ontology can become a training run.

[04:51]
**Erika Byun:** In blue, AIP prepares the examples, tools, and scoring rules. In yellow, Tinker samples candidate responses and computes the weight updates. Those checkpoints come back to AIP for held-out evaluation before we serve the approved model in AIP.

[VISUAL @ 04:51]: Post-Training Studio Architecture:
- Foundry (Blue):
  - Feedback (Responses, decisions, outcomes)
  - ML pipeline (Prompts, tools, scoring)
  - Wildfire Response (Operation logs)
  - Models (Registry, serving)
- Tinker (Yellow):
  - Sampling (Rollout, inference)
  - Training (Gradients, weight updates)
  - Eval (Held-out evaluation)

For Mesilla, each training problem is one device in one event. We predict the probability that this utility's officer would de-energize it. Of just over 3,000 decision records here, more than 2,200 have an answer key.

[05:28]
Our model's probability is its prediction, but our officer's recorded action is a label, and our real-world results are the evidence to evaluate impact and accuracy. As officers log new decisions, a trigger can start another run for evaluation. The model can look up a device, retrieve past results and decisions, or query related objects.

[VISUAL @ 05:21]: Feedback Screen:
- Total records: 3,097
- Answer keys: 2,263
- Triggers: 301
- Flowchart showing: [PSPS] Event -> [PSPS] De-energization Decision -> [PSPS] Device.

[05:53]
Each tool sees the record as it stood when the case was posed. A decision or patrol result that arrived later stays out of a tool response. The training loop can directly use the label after the prediction is submitted. So let's set the time gate to 2025, and you can see which ontology MCP queries are available to the agent.

[VISUAL @ 05:50]: ML Pipeline Screen:
- Time bounds slider.
- Ontology data: [PSPS] De-energization Decision.
- Tools: get_psps_event, get_psps_device, get_psps_patrols.
- Train/test split: 1,962 / 301.

[06:16]
Here's our breaker Blue Grasshopper again, this time inside AIP with the new time travel, our dedicated state machine for the ontology dataset. Changing the "as of" date changes which records are visible. And that's how we can replay a historical decision against information an officer could have seen at that point.

[VISUAL @ 06:16]: AIP Table View:
- Dataset: breaker_bluegrasshopper_decision
- Query: `SELECT * FROM foundry_ontology.breaker_bluegrasshopper_decision WHERE __as_of_date = '2023-12-10'`
- Columns: device_id, event_id, decision_time, officer_id, action (De-energized), lines_exposed, customers_affected.

[06:37]
The agent's prompt asks for a probability and a short explanation with citations, and the rubric grades whether those citations support the answer. We split by event and date, so six later events stay in the test set. We're sampling 64 responses for each of the 16 problems per optimizer step.

[VISUAL @ 06:37]: Prompt & Scoring Screen:
- Prompt: "You are a Public Safety Power Shutoff (PSPS) analyst at an electric utility... Predict the probability that the utility's officer would de-energize this device."
- Scoring Rubric: Judge (Inkling 2 Small), Rubric (Citations support answer).

[07:00]
So let's go ahead and begin. This run initializes from a saved checkpoint. At the bottom, the logs show Tinker loading the checkpoint, then starting the first batch. Each rollout runs the model against the point-in-time tools and records its predicted probability and explanation.

[VISUAL @ 07:00]: Training Run Dashboard:
- Run ID: psps-r3
- Status: Running (Step 3/366)
- Mean reward per step graph.
- Held-out Brier score graph.
- Logs: "Load record started... batch 1... optimizer step 1... checkpoint saved."

[07:19]
Each checkpoint is scored on the holdout. In PSPS-R3, the Brier score goes from 0.162 to 0.094. A lower Brier score is better. The device stayed on. A 20% shutoff prediction earns 0.96 for squared error, plus a quarter point for a grounded explanation.

[VISUAL @ 07:13]: Training Progress:
- Mean reward: Increasing from ~0.4 to ~0.8.
- Brier score: Decreasing from 0.162 to 0.094.
- Calibration curve: Showing predicted vs. actual probabilities.

[07:43]
And that's what lets us tailor this model to one customer. Their ontology defines the decision, the evidence the model can access, and the outcome the team can use to test whether recommendations help. Then Tinker lets the team build that task and scoring rule into its own training loop. The customer owns the fine-tuned weights and the loop and can serve them on their preferred inference provider, including ours, which is in public beta as of yesterday.

[08:12]
**Sid Singh:** We purpose-built agents for this job. And the plan went from covering 10 damaged lines to 13. That keeps power on for nearly 4,800 more people, including hospitals and other critical facilities. And we can go from reviewing 30 devices to reviewing every device on our network. That helps operators reduce outages and wildfire risk.

[VISUAL @ 08:12]: Impact Dashboard:
- Shutoff curve graph: Comparing "Officer's Plan" vs. "Model's Plan".
- Impact:
  - 135,402 customers with power.
  - 6,893 medical baseline customers.
  - 4,688 critical facilities.
  - 13 damaged lines covered (vs 10).
  - 116 hospitals.

[08:33]
Language models showed us what general knowledge can do at scale, but your business isn't built on general knowledge. With AIP and Tinker, you have all the power of LLMs building on what makes your business unique, without handing over that advantage to someone else. And it's available today. That can mean a delivery that arrives on time, a clinician with more time for a patient, or a hospital that keeps running when disaster strikes. Thank you.

[08:59]
[Music]

## Key facts
- Transcribed directly from public YouTube video via Vertex AI Gemini (`ap-yt-transcribe`, `gemini-3-flash-preview`, `fps=0.2`, `medium`).

## Corrections log
- None (raw multimodal transcript preserved verbatim; `[VISUAL @ MM:SS]` tags retained).
