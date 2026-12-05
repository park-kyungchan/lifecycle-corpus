---
event: devcon6
index: 22
video_id: 0OVIL8Yb4dA
title: "Startup Fellowship 002: Antonine | DevCon 6"
url: https://www.youtube.com/watch?v=0OVIL8Yb4dA
duration: 5:31
session_type: startup-fellowship
speakers:
  - name: Zach Wilson
    role: Founder and CEO, Antonine
products: [Foundry, Ontology]
organizations: [Antonine]
summary: Zach Wilson presents Antonine, a deal-intelligence product for private equity firms, family offices and real estate investors. It turns a deal teaser into a diligence screen, a first-pass IC memo and a pre-populated financial model in under 10 minutes, work that he says takes an analyst 6 to 10 hours. A demo shows an Excel model saved as a template into the Ontology and a teaser uploaded to produce a scored digest, memo and populated model. He closes with why Foundry mattered, citing the Ontology, agent orchestration and multi-tenant security. The transcript has a short gap between 02:35 and 03:50 in the source.
keywords: [private equity, deal intelligence, diligence, ic memo, financial model, excel plugin, ontology, agent orchestration, multi-tenant security, startup fellowship]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-22-0OVIL8Yb4dA.md
corrections: 2
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Startup Fellowship 002: Antonine | DevCon 6

## TL;DR
- Antonine accelerates initial diligence for private equity, family offices and real estate: screening, an IC memo and a first-pass financial model.
- A process that may take an analyst 6 to 10 hours is done in just under 10 minutes.
- Deals are screened against the firm's investment criteria, and users interact through an Excel-native plugin.
- Everything lives in the Ontology and creates deal objects with each pass, so every deal makes the system smarter.
- The demo exports the IC memo to Word and populates the financial model inputs from the uploaded teaser.
- Antonine went from idea to a deployable production web app in just months on Foundry, with an agent orchestration layer and multi-tenant security.

## Outline
1. [00:00-00:13] Introduction
2. [00:13-01:51] Problem and product
   2.1 [00:19-00:46] What Antonine does and the speed claim
   2.2 [00:46-01:19] Why diligence is the bottleneck
   2.3 [01:19-01:51] Documents in, decisions out
3. [01:51-04:49] Demo
   3.1 [01:55-02:26] Saving the Excel model as a template into the Ontology
   3.2 [02:26-02:35] Uploading a deal teaser
   3.3 [03:50-04:49] Scored digest, IC memo and populated financial model
4. [04:49-05:31] Why Foundry

## Transcript

### [00:00-00:13] Introduction

[00:00] **Announcer:** Please welcome founder and CEO at Antonine, Zach Wilson.

### [00:13-01:51] Problem and product

[00:13] **Zach Wilson:** Hello, everyone. Thank you for your time. I'm Zach Wilson, founder and CEO of Antonine.

[00:19] **Zach Wilson:** Antonine focuses on accelerating deal investment and providing deal intelligence for private equity, family offices, and real estate.

[00:29] **Zach Wilson:** Where we land is the initial diligence of when a deal comes through the door, and you have to put together a screening and an IC memo, and the first pass of a model, we help accelerate that.

[00:39] **Zach Wilson:** A process that may take an analyst anywhere from 6 to 10 hours, we do in just under 10 minutes.

[00:46] **Zach Wilson:** Diligence is the bottleneck. You might imagine as an analyst or an associate, you have 10 deals coming in the door while working on live deal work at the same time.

[00:54] **Zach Wilson:** At this point, LLMs have infiltrated all PE firms, so analysis itself is commoditized. Ultimately, what you really need is compounding intelligence and an understanding of a firm's actual workflows.

[01:08] **Zach Wilson:** Lean deal teams have limited bandwidth, and the knowledge that these employees have lives in their heads, and the AI doesn't intuitively know this stuff.

[01:19] **Zach Wilson:** So our motto is documents in, and decisions out in minutes. Drop in deal materials, and you'll receive a diligence screen, IC memo, and first pass of a financial model in seconds.

[01:30] **Zach Wilson:** Deals are screened against your firm's investment criteria, and you can interact with the platform directly via an Excel-native plugin.

[01:38] **Zach Wilson:** All of this exists within the Ontology and creates deal objects with each pass. So every deal makes your system smarter and compounds accordingly.

### [01:51-04:49] Demo

[01:51] **Zach Wilson:** So now we'll take a look at the demo.

[01:55] **Zach Wilson:** So here, we'll take the place of a private equity analyst or associate, and this is an example of what our financial model might look like. You'll see on the right-hand side, we've got our Excel model plugin. So we'll go ahead and save this model as a template.

[02:14] **Zach Wilson:** And saving this essentially adds it to the Ontology as an input directly.

[02:26] **Zach Wilson:** So now that that's added to the Ontology, what we'll then do is move over to the SDK [?] and upload the deal directly here.

[02:35] **Zach Wilson:** So this is an example of what our deal might look like. It's going to be a one- to two-page teaser. This would be provided by an investment bank for a deal that they're bringing to market.

[03:50] **Zach Wilson:** [The source skips from 02:35 to 03:50 here.] ...get a digest like this with a scoring breakdown of why the deal scored the way it did, key financial metrics, and a first pass of an IC memo accordingly, which could be exported to Word, and the analyst could take it from there and start editing directly.

[04:07] **Zach Wilson:** And then this would be where they actually populate the financial model. And those inputs that are extracted from the deal are then actually populated into the inputs of the financial model on a first pass.

[04:21] **Zach Wilson:** So this would look something like this. The initial pass that we had where these were all zero inputs, these were pulled from that teaser and are now inputted directly. So we have a first pass of a model that we could then take to IC memo accordingly.

[04:36] **Zach Wilson:** At a quick glance, this is what our IC memo might look like. So five to 10 pages explaining everything from the business, the risks, why we should do this deal, as such.

[04:49] **Zach Wilson:** We'll return back to the slides, please.

### [04:49-05:31] Why Foundry

[04:53] **Zach Wilson:** So all in all, why Foundry for Antonine? Well, the Ontology is the serious compounding effect and the real dealbreaker of why this is such a powerful tool.

[05:04] **Zach Wilson:** We're able to ship enterprise software with an agent orchestration layer and provide multi-tenant security accordingly.

[05:11] **Zach Wilson:** We went from idea to deployable production web app in just months.

[05:15] **Zach Wilson:** Foundry was able to help us accelerate execution and product development at an enterprise level.

[05:21] **Zach Wilson:** Thank you for your time. Really appreciate it.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Analyst time for initial diligence | 6 to 10 hours | 00:39 |
| Antonine time for the same process | just under 10 minutes | 00:39 |
| Deals an analyst might have incoming at once | 10 | 00:46 |
| Teaser length | one to two pages | 02:35 |
| IC memo length | five to 10 pages | 04:36 |
| Time from idea to deployable production web app | just months | 05:11 |
| Target customers | private equity, family offices, real estate | 00:19 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 02:26 | SDK | SDK [?] | low | Possibly OSDK given the Foundry context, but the speaker says only "SDK" |
| 03:50 | Speaker (unlabeled line) | Zach Wilson | high | Continuation of the single presenter after the chunk break |
