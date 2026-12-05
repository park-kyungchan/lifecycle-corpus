---
event: devcon6
index: 12
video_id: Kr8D6xm14NU
title: "Feature Release: Bring Your Own Model to AIP with Registered Models"
url: https://www.youtube.com/watch?v=Kr8D6xm14NU
duration: 1:55
session_type: feature-release
speakers:
  - name: Saakshaat
    role: AIP Infra team, Palantir
products: [AIP, Foundry, AI FDE]
organizations: []
summary: Saakshaat of the AIP Infra team introduces Registered Models, a way to bring models from any provider or account into Foundry and use them across AIP apps. Models can come from a hosted provider through a REST API Data Connection or from a compute module in Foundry. The demo registers a Gemma 4 model running in a compute module through Control Panel and then uses it in AI FDE. Compute modules backed by registered models support LLM federation and self-hosted, sovereign AI.
keywords: [registered models, bring your own model, compute modules, llm federation, sovereign ai, control panel, rest api data connection, tool calling, rate limits, gemma 4]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-12-Kr8D6xm14NU.md
corrections: 3
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Feature Release: Bring Your Own Model to AIP with Registered Models

## TL;DR
- Registered Models let users bring their own models to Foundry and use them as first-class citizens across every AIP app.
- Models can come from a hosted provider via a REST API Data Connection or from a compute module in Foundry.
- Registered models support AIP-native features such as rate limits and tool calling.
- Compute modules backed by registered models enable LLM federation and self-hosting, described as sovereign AI.
- The demo registers a Gemma 4 model in Control Panel and uses it in AI FDE with Foundry-specific context.

## Outline
1. [00:00-00:33] Introduction to Registered Models
2. [00:33-01:05] Hosted models and compute modules
   2.1 [00:33-00:49] Example: custom proxy to GPT-5.2
   2.2 [00:49-01:05] Compute modules, LLM federation, sovereign AI
3. [01:05-01:53] Demo: Gemma 4 in a compute module
   3.1 [01:05-01:27] Registering in Control Panel
   3.2 [01:27-01:48] Using the model in AI FDE
4. [01:48-01:55] Closing

## Transcript
### [00:01-00:33] Introduction to Registered Models

[00:01] **Saakshaat:** Hey, I'm Saakshaat and I work on the AIP Infra team at Palantir. We're going to be talking about a brand new offering in AIP called Registered Models. Registered Models in AIP are a way to bring your own models to Foundry and use them as first-class citizens across every AIP app. Any provider, any account. Register them once and use them everywhere. Models can come from anywhere: a hosted provider via a REST API Data Connection, or your own model running in a compute module in Foundry.

### [00:33-01:05] Hosted models and compute modules

[00:33] **Saakshaat:** Take this registered model, for example. This is our own custom proxy to GPT-5.2 hosted outside Foundry, and we're able to connect to it across AIP and configure it with AIP-native features like rate limits and new capabilities like tool calling. We're also launching compute modules backed by registered models, which let you handle complex cases like LLM federation and self-hosting your own models in Foundry, unlocking sovereign AI: your own hardware, your own GPUs, and your own models.

### [01:05-01:53] Demo: Gemma 4 in a compute module

[01:05] **Saakshaat:** Let's take a look at this example where we're running a Gemma 4 model inside a compute module. We're going to register this in Control Panel. So, we're going to select the source. We're going to configure the provider, the endpoints, and the capabilities. And we're going to register it with AIP. This is now available across all supported AIP apps. So, let's use this in AI FDE. I can now see this model in the native model selector, and as a Foundry user, I'm able to select this. So, let's ask it a question. We see that AI FDE was able to use the Gemma 4 model that's running in a compute module that we just registered, and it was able to answer with Foundry-specific context.

[01:48] **Saakshaat:** That is Registered Models. Bring your own models to Foundry however you need to. Check it out.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Registered Models scope | Any provider, any account; register once, use everywhere in AIP apps | 00:11 |
| Model sources | REST API Data Connection (hosted provider) or compute module in Foundry | 00:24 |
| Example proxy model | Custom proxy to GPT-5.2 hosted outside Foundry | 00:36 |
| AIP-native features shown | Rate limits, tool calling | 00:36 |
| Launch | Compute modules backed by registered models (LLM federation, self-hosting) | 00:49 |
| Demo model | Gemma 4 in a compute module, registered in Control Panel, used in AI FDE | 01:05 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 01:27 | AIPDE | AI FDE | high | Canonical product name |
| 01:39 | AIPDE | AI FDE | high | Canonical product name |
| 00:36 | GPT-5.2 | GPT-5.2 | low | Kept as spoken; version number not verifiable from source |
