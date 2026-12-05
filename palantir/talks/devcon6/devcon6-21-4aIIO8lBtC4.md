---
event: devcon6
index: 21
video_id: 4aIIO8lBtC4
title: "Startup Fellowship 002: Infiltrate Bio"
url: https://www.youtube.com/watch?v=4aIIO8lBtC4
duration: 5:57
session_type: startup-fellowship
speakers:
  - name: Jon Chen
    role: Co-founder and CEO, Infiltrate Bio
products: [Foundry, Ontology, AIP]
organizations: [Infiltrate Bio, Georgia Tech, IsoPlexis]
summary: Jon Chen, CEO and co-founder of Infiltrate Bio, describes a platform that optimizes cell and immune therapies for solid tumors by recreating tumor blood vessel physiology on a chip and observing how cells behave. The platform produces large amounts of unstructured data, so the company built on Foundry, modeling sensor runs and cell tracks as ontology objects forming a digital twin. In about 8 weeks Foundry took them from an internal analysis tool toward a SaaS product. A dashboard demo compares cell products across development stages, with an AI analyst assisting reporting.
keywords: [infiltrate bio, cell therapy, immunotherapy, solid tumors, foundry, ontology, digital twin, saas, unstructured data, ai analyst, car-t, startup fellowship]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-21-4aIIO8lBtC4.md
corrections: 3
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Startup Fellowship 002: Infiltrate Bio

## TL;DR
- Infiltrate Bio builds a biomimetic platform that recreates tumor blood vessel physiology to predict tumor infiltration potential of immune cells.
- One in three people develop cancer, and 90% of those cases are solid tumors, per the speaker.
- The platform produces large amounts of unstructured data, so the company chose Foundry; the chip is the sensor and Foundry is the brain.
- Each sensor run is an ontology object, decomposed into cell track objects and recomposed into the sample run, forming a digital twin.
- Within weeks, experiment metadata, chip runs, machine learning and quality metrics were in one governed environment, shifting the business model toward a SaaS product.
- Over 8 weeks, the work moved from an analysis workflow to the foundations of a SaaS platform.

## Outline
1. [00:00-01:15] Introduction and problem
   1.1 [00:16-00:50] Solid tumors and cancer statistics
   1.2 [00:50-01:15] Biomimetic platform
2. [01:15-02:40] Why Foundry
   2.1 [01:15-01:58] From analysis tool to product
   2.2 [01:58-02:40] Architecture in the Ontology
3. [03:50-04:43] Demo: dashboards and AI analyst
4. [04:43-05:18] Takeaways and next steps
5. [05:18-05:57] Team and closing

## Transcript
### [00:00-01:15] Introduction and problem

[00:00] **Announcer:** Please welcome co-founder and CEO at Infiltrate Bio, Jon Chen.

[00:16] **Jon Chen:** Hi, I'm Jon Chen, CEO and co-founder of Infiltrate Bio. And we're building a platform to optimize cell and immune therapies for solid tumors. If we could understand which immune cells actually get to tumors, we can build better therapies, select better candidates, and ultimately improve outcomes for patients. One in three people will develop cancer at some point in their lifetimes, and 90% of these will be solid tumors. Next-generation therapies have shown incredible promise in blood cancers, but solid tumors are still largely out of reach. The real challenge is getting the cells to actually reach the tumor. And so what we've done at our company is build a biomimetic platform that recreates the physiology of the tumor blood vessels and lets us watch how cells behave, how they roll, adhere, to predict the tumor infiltration potential of these cells. The catch though, is that it produces an enormous amount of unstructured data that is really difficult to deal with.

### [01:15-01:58] Why Foundry

[01:15] **Jon Chen:** And so that's exactly why we chose to build on Foundry. Essentially, our platform, our chip, is the sensor, and Foundry is the brain. Initially, we thought we were building an analysis tool, just something to process our own data with and to help us run our experiments faster. What we didn't anticipate was how quickly we could build on Foundry and how that could take us from analysis to an actual product. And within weeks, we had brought experiment metadata, chip runs, machine learning off of our platform, quality metrics, et cetera, into one governed environment. And that really helped us change how we looked at our business model. Instead of keeping it internal, we could build a SaaS product with the security and governance that our partners expect.

### [01:58-02:40] Architecture in the Ontology

[01:58] **Jon Chen:** So, here's the architecture. What you're looking at here is every sensor run, fed into Palantir's ontology and modeled as an object. So, each one of those nodes is a decomposed construct from the raw feed off of each individual sensor run. And that breaks down into individual cell tracks, and we recompose that where each cell track then becomes its own object and assembles back into each full sample run. And together that structure essentially forms a digital twin. And our AI and machine learning models built on Foundry turn that raw data into measurable attributes.

[02:40] *[Source gap: the transcript has no text between 02:40 and 03:50; the demo walkthrough begins mid-sentence.]*

### [03:50-04:43] Demo: dashboards and AI analyst

[03:50] **Jon Chen:** ...at the different stages progressively through that drug development process. And so, what I want to see is these cell products are actually improving or staying high quality through the entire process, and so that will be a green process line across the entire development. And what I don't want to see is something that maybe starts out good and drops off, or something that just consistently is bad across the entire process.

[04:18] **Jon Chen:** If I want to look at more in-depth data, I can take a look at the samples themselves. You can see here CART-A has a better profile than CART-B. There's an AI analyst that tells you which products, which manufacturing workflows are better, and you can have that assist you to develop reports, as well.

### [04:38-05:18] Takeaways and next steps

[04:38] **Jon Chen:** So, let's go back to the slides. So, the biggest takeaway that we had in the last 8 weeks is that Foundry fundamentally changed what we thought we were building. We started with an analysis workflow, and we ended with the foundations of a SaaS platform. So, the next step is to grow this with our customers to move from internal workflows to a standard for cell therapy and immunotherapy development.

[05:03] **Jon Chen:** And recently, our data was accepted into a high-impact publication, and we've been shortlisted for an industry award, and we're really excited to be able to announce that in the coming months, so please stay tuned.

### [05:18-05:57] Team and closing

[05:18] **Jon Chen:** Here's our team. Susan Thomas is our scientific co-founder. She's a Woodruff Professor at Georgia Tech, a leader in immune cell trafficking and engineered microphysiological systems. And previously, I was the technology co-founder of IsoPlexis, a single-cell proteomics company that we took from research bench to early platform scaling to IPO and eventual acquisition.

[05:43] **Jon Chen:** And together with Foundry, we're taking on some of the world's most challenging diseases. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Cancer incidence | One in three people will develop cancer in their lifetime | 00:36 |
| Solid tumor share | 90% of cancers are solid tumors | 00:40 |
| Time to unified governed environment | Within weeks | 01:38 |
| Duration of Foundry work | Last 8 weeks | 04:43 |
| Data model | Sensor run -> object; cell tracks -> objects; recomposed into sample run (digital twin) | 02:02 |
| Publication/award | Data accepted into a high-impact publication; shortlisted for an industry award | 05:03 |
| Scientific co-founder | Susan Thomas, Woodruff Professor at Georgia Tech | 05:18 |
| Prior company | IsoPlexis (single-cell proteomics), taken to IPO and acquisition | 05:18 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:16 | Infiltrate Bio / Jon Chen | Infiltrate Bio / Jon Chen | medium | Names as spoken; spelling not verifiable |
| 04:18 | CART-A / CART-B | CART-A / CART-B | low | Kept as transcribed; likely CAR-T product labels |
| 05:03 | a industry award | an industry award | high | Grammar |
