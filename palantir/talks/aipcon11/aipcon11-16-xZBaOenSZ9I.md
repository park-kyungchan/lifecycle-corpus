---
event: aipcon11
index: 16
video_id: xZBaOenSZ9I
title: "Sovereign AI for the Compute Supply Chain | NVIDIA at AIPCon 11"
url: https://www.youtube.com/watch?v=xZBaOenSZ9I
duration: 11:41
session_type: customer-talk
speakers:
  - name: Alex Nephus
    role: Senior director of solution architecture, NVIDIA
  - name: Unknown speaker 1
products: [Foundry, Ontology, AIP Logic, Agent Engine, AIP Autopilot, Command Center, cuOpt, NeMo Data Designer, AutoModel, Nemotron]
organizations: [NVIDIA, Palantir]
summary: NVIDIA's Alex Nephus explains how NVIDIA built Command Center with Palantir to solve the constrained material allocation problem in its compute supply chain. The Ontology connects materials, manufacturers, sites, commits, capacity and allocations, and cuOpt with AIP Logic and Agent Engine runs what-if scenarios. Analyst allocation decisions become a built-in benchmark for fine-tuning Nemotron models, with synthetic data from NeMo Data Designer. A small post-trained model outperformed the largest model, and the whole stack runs on premises on NVIDIA's AI Factory reference architecture as the Palantir Sovereign AI Operating System.
keywords: [sovereign ai, supply chain, constrained material allocation, command center, ontology, fine-tuning, nemotron, cuopt, synthetic data, human-in-the-loop, on-premises, governed learning loop]
source: palantir/raw/talks/aipcon11/aipcon11-16-xZBaOenSZ9I.md
corrections: 15
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Sovereign AI for the Compute Supply Chain | NVIDIA at AIPCon 11

## TL;DR
- NVIDIA built Command Center with Palantir to give its supply chain team a single view for constrained material allocation, tracking the time of ownership metric against throughput. [01:15]
- The Ontology connects materials, manufacturers, sites, commits, capacity and allocations in a governed data layer. [02:58]
- NVIDIA solved the allocation problem with cuOpt, its decision optimization library and linear solver, combined with Palantir's AIP Logic and Agent Engine for what-if scenarios. [04:11]
- Analysts' saved allocation decisions in Foundry form a continually evolving benchmark and eval suite for fine-tuning. [06:39]
- The smallest, most efficient post-trained Nemotron model outperformed the largest model, and retraining takes a single GPU and a couple of hours. [09:07]
- The whole stack runs on premises on NVIDIA's AI Factory reference architecture, published jointly as the Palantir Sovereign AI Operating System. [10:10]

## Outline
1. [00:06-01:15] The supply chain challenge
2. [01:15-02:26] Constrained material allocation and time of ownership
3. [02:26-02:58] Command Center
4. [02:58-04:39] Ontology as the operating context, and cuOpt
   4.1 [02:58-03:36] Expanding the view to partners
   4.2 [03:36-04:39] Mapping dependencies and solving with cuOpt, AIP Logic and Agent Engine
5. [04:39-05:08] What-if scenarios
6. [05:08-06:05] Human expertise and tribal knowledge
7. [06:05-07:05] Workflows for analysts and a built-in benchmark
8. [07:05-09:07] Synthetic data, fine-tuning and the continuous loop
   8.1 [07:05-07:44] Synthetic data with NeMo Data Designer
   8.2 [07:44-08:36] Fine-tuning and back-testing
   8.3 [08:36-09:07] Continuous fine-tuning and codified knowledge
9. [09:07-10:10] What we learned and fine-tuning results
10. [10:10-11:41] Running on premises and the governed learning loop

## Transcript
### [00:06-01:15] The supply chain challenge

[00:06] **Unknown speaker 1:** Please welcome senior director of solution architecture of NVIDIA, Alex Nephus.

[00:06] **Alex Nephus:** Thank you. Thank you. The world is constrained by a lack of compute. NVIDIA views our supply chain as starting at the wafer and ending at the first token that's produced. And there's unprecedented demand for our products right now. They power all the AI workloads, probably of everyone in this room.

And the question we have is how do we keep up with all of you and your insatiable demand? To do this, NVIDIA needs unprecedented visibility to identify constraints so that we can build the world's most resilient supply chain. We need to maintain a reliable AI infrastructure supply chain. This is a Grace Blackwell NVL72. It has millions of parts that come from thousands of suppliers who are spread across the globe. Whether you know it or not, this machine is likely running your AI workloads today. Take the compute [?]. It has its own bill of materials, suppliers, and lead times.

### [01:15-02:26] Constrained material allocation and time of ownership

[01:15] **Alex Nephus:** Dozens of individual OEMs are dependent on getting that same compute board in order to build the final system. However, our manufacturers can't start until they have all the critical components they need: CPUs, GPUs, memory, and many more. We call this the constrained material allocation problem, or CMA. And it's the hardest problem we face in supply chain: optimizing the allocation of those components. Some are coming directly from us, others are on consignment, but we're stocking anyway. We want to optimize not just production volume, but we want to minimize the amount of time that those critical components are sitting waiting for other material to show up before we can build those boards. And we have a name for this. We call it time of ownership, or "to" [?], the most important metric that we have. The goal is to minimize it. That's what keeps material moving from to the frontier [?] where it starts producing AI tokens that all of you are consuming. NVIDIA needs a single view of all of that information in order to make the proper allocation decisions for those critical components. So that's what we worked with Palantir to build, and we called it Command Center. You can see it right here.

### [02:26-02:58] Command Center

[02:26] **Alex Nephus:** It takes all that data and makes it visible to our supply chain team. Now they can see where the blockers are. They can figure out which of our suppliers carry the most risk. They can see how realistic a factory's build commits really are. It lets our teams make the right decision. For instance, this graph here is basically showing you, the blue line is that "to" [?] metric. We want it to be going down. We want the green line, which is throughput, to be going up. Very simple way to think about it, but all this data needs to get aggregated in one place in order to see that view.

### [02:58-04:39] Ontology as the operating context, and cuOpt

[02:58] **Alex Nephus:** So today, this is for NVIDIA, but soon we're going to bring it to partners. We think of our supply chain as going both upstream and downstream. And we want everybody to see the path of those critical components all the way from the wafer through the system to the first token produced. So we want to expand beyond just our boundary. Underneath, Palantir is providing the operating context for all of this. The Ontology is connecting materials, manufacturers, sites, commits, capacity, allocations. It's helping us put expected output versus the actual output. It all lives in the Ontology in a governed data layer. Dr. Karp talks about chips and Ontology. This is Ontology for chips. We can look at manufacturers capable of building that Blackwell compute module I showed you a minute ago. We map all the dependencies. We work backwards through the supply chain. We factor in shipping, and we can assess what each factory can produce. There are thousands and thousands of different factors. It's complicated, as Dr. Karp mentioned, but it can be done. The sheer scale of our supply chain, the fact that we're on an exponential growth curve, makes solving this problem and calculating this problem nearly intractable. But we did it using cuOpt. cuOpt is NVIDIA's decision optimization library. It's a linear solver, and we're leveraging Palantir's AIP Logic plus their Agent Engine. I hope you just saw the agent running on the right-hand side of here.

### [04:39-05:08] What-if scenarios

[04:39] **Alex Nephus:** Incredibly powerful. With their Agent Engine, we can describe really complex operational scenarios and then we can model solutions to those. And once you have a solver, you can start exploring solution space. I can run all the what-if scenarios. What if I had 10% less memory in this period? What if I stood up another factory site? And in an instant we can plan and allocate, building a new plan.

### [05:08-06:05] Human expertise and tribal knowledge

[05:08] **Alex Nephus:** But as you might have noticed, within here on the left side, there's a lot of things that you can't work into a mathematical model: information that we captured in the Ontology that's qualitative, like emails, events, call transcripts, and notes. We can present that to our analysts in the workflows. This helps them in their decision-making process. But at the end of the day, the math just isn't accurate without those humans, without adjustments from our expert supply chain planners.

They have this tribal knowledge. They all have years of experience, emails that they're exchanging with partners on a daily, weekly basis. They're monitoring events. They're looking for new storms that are on the horizon, or labor actions. Every day they get a debrief from all our contract manufacturers in their inbox, and all of this is basically feeding an instinct that they have on what the correct material allocation should be for the coming cycle.

### [06:05-07:05] Workflows for analysts and a built-in benchmark

[06:05] **Alex Nephus:** So with Palantir we needed to start by just building the workflows for those humans. We give them access to all of that data. We give them historic trends, and we help them see the evidence to make those decisions. Our analysts are at their absolute best when they have a complete picture, and we want to capture those moments of brilliance. Their tribal knowledge then becomes the explicit decision logic that can live in the Ontology. But data alone is not enough for us to build a model. We need a benchmark. And the great thing about Foundry was we are able to build the benchmark right into the platform.

When the analyst makes their allocation decision, they can save out the way that they did their allocation. And this creates a natural benchmark and eval suite for us to look at later. It's better than just a static benchmark that people usually use to train models because it's always improving and it's always evolving with the reality of the operational side of this application. On the screen you're seeing Palantir's Autopilot.

### [07:05-09:07] Synthetic data, fine-tuning and the continuous loop

[07:05] **Alex Nephus:** Along with Palantir developers, we pushed even further by integrating something called NeMo Data Designer. It's a synthetic data generation library. What it let us do is basically take one week's worth of sample information and make that look like months' worth of samples. We have sparse supply chain data, and we needed this to sort of bootstrap and get this project going. You probably also noticed in the visuals behind me, a lot of these don't look like normal NVIDIA suppliers because they're fictional names and events. Data Designer not only creates this synthetic data for us, it allows us to anonymize the data, protect privacy, while still keeping the core signal that we need to train off of.

Palantir has embedded NVIDIA Nemotron open models and AutoModel, our fine-tuning library, into their platform. We use the inputs from the experts. We add the ground truth from the system, and we fine-tune the model. We already have those benchmarks I mentioned from our analysts. So we now have a reliable way to evaluate the model. We know what good is. So for example, if I take this candidate model, I can now go run it back, do the back test two months ago and say, will it make the same decision that the analyst would make? If the model shows improvement, great. We can deploy it back into the workflow, and now we have an assistive technology for our supply chain experts. And that closes the loop. Then we can start building the next iteration of the model.

You don't fine-tune once. You fine-tune continuously within the product. This takes all the cognitive load, or some of the cognitive load I should say, off of our professionals so that they can cover a lot more ground, do more. It codifies our tribal knowledge so that we can onboard new analysts quicker, and now every analyst is learning from every other analyst because they have this model that we're putting our knowledge in. We captured our alpha and we trained it into a model.

### [09:07-10:10] What we learned and fine-tuning results

[09:07] **Alex Nephus:** So here's what we learned. We couldn't have started this process until we built the workflows in Palantir. We needed a way to capture all that data and get it into the Ontology. So we needed Foundry. We needed Ontology. The next thing we did is we evaluated all of our Nemotron open models, small, medium, large. We just took the out-of-box performance. Then we put them through post-training, and we were able to get the smallest, most efficient model, called Nemotron 35 Lightning [?], to outperform our largest model, Nemotron 3 Ultra, and by a large gap. A small purpose-raed [?] model will outperform the predictive correctness of the biggest model, 10, 20 times bigger. Retraining this model too, we can do this on just a single GPU in a couple of hours. This lowers the bar, meaning that we can be retraining more and more often, really as often as we like, weekly, nightly, basically any time we have the signal that we have enough data that we could be improving the decision intelligence.

### [10:10-11:41] Running on premises and the governed learning loop

[10:10] **Alex Nephus:** So here's where we are today. The Ontology, the workflows, the fine-tuning, it's running entirely on premises at NVIDIA. Given that this is sensitive supply chain data, that seemed like the smart choice. The hardware baseline is NVIDIA's AI Factory reference architecture. We worked with Palantir to port their stack and run on this opinionated version of the reference architecture. We published this together jointly, and it's called the Palantir Sovereign AI Operating System. It's available to all of you. You can see the blueprint. It's up online. Above that is the model and application layer. Post-trained Nemotron 35 Lightning [?] is the open-weight model behind Command Center. We're running our sensitive supply chain data and intelligence within there, within sovereign infrastructure. NeMo post-training libraries and the Palantir Ontology are the things that let us turn Nemotron into a supply-chain domain-specialized model. And Palantir's AIP Autopilot is the piece of their platform that brings that all together. It lets us trigger retraining in AutoModel based on the planner's feedback. It lets us do the evaluation against the benchmark and the historic data. So together with Palantir, we've built a governed learning loop. It started with operational data. We built a model. We use that, and our analysts use that, to make better decision intelligence. And now we're back to operational data, and we can do it all over again. Thank you for your time.

## Key facts
| Fact | Value | Time |
|---|---|---|
| NVIDIA's view of its supply chain | Starts at the wafer, ends at the first token produced | 00:06 |
| Machine used as example | Grace Blackwell NVL72, millions of parts from thousands of suppliers | 00:34 |
| Problem name | Constrained material allocation (CMA) | 01:15 |
| Key metric | Time of ownership (acronym uncertain), to be minimized; throughput to go up | 01:50 |
| Application built with Palantir | Command Center | 01:50 |
| Optimization library | cuOpt, a linear solver | 04:11 |
| Example what-if scenario | 10% less memory in a period; standing up another factory site | 04:39 |
| Synthetic data | One week of sample data expanded to look like months of samples (NeMo Data Designer) | 07:05 |
| Model result | Smallest Nemotron model (Nemotron 35 Lightning [?]) outperformed the largest, Nemotron 3 Ultra, by a large gap | 09:07 |
| Retraining cost | A single GPU, a couple of hours | 09:43 |
| Retraining cadence | Weekly, nightly, or any time enough new data exists | 09:43 |
| Deployment | Entirely on premises at NVIDIA, on the AI Factory reference architecture | 10:10 |
| Published blueprint | Palantir Sovereign AI Operating System | 10:10 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 01:50, 02:58, 06:05, 06:39, 07:44, 09:07, 10:10, 10:49, 11:16 | Palunteer | Palantir | high | Company name misrecognized; context is the Palantir partnership. |
| 04:11, 07:05, 10:49 | Palanteer | Palantir | high | Company name misrecognized. |
| 02:26 | a facto's | a factory's | high | Truncated word (02:26 chunk). |
| 03:36 | black wall | Blackwell | high | NVIDIA GPU architecture, same as "Grace Blackwell NVL72" earlier. |
| 04:11 | Co-opt | cuOpt | high | NVIDIA cuOpt, a decision optimization library and linear solver. |
| 04:11, 04:39 | AIP logic / agent engine | AIP Logic / Agent Engine | high | Canonical Palantir product names. |
| 07:44, 09:07, 10:10 | Neotron | Nemotron | high | NVIDIA Nemotron open models. |
| 07:44, 10:49 | auto model | AutoModel | medium | NeMo AutoModel, described as the fine-tuning library. |
| 09:07, 10:10 | Neotron 35 Lightning | Nemotron 35 Lightning [?] | low | Family name certain; the model name and version "35 Lightning" are not certain, so the raw wording is kept and flagged. |
| 09:07 | Neotron 3 Ultra | Nemotron 3 Ultra | high | Family name corrected; version as spoken. |
| 09:43 | one 10 20 times bigger | 10, 20 times bigger | medium | Leading "one" treated as a false start; both numbers kept as spoken. |
| 09:07 | purpose-raed | purpose-raed [?] | low | Word not recoverable with certainty; raw wording kept. |
| 00:34 | Take the comput. | Take the compute [?] | low | Truncated word; the intended noun is likely "compute" but not certain. |
| 01:50, 02:26 | time of ownership or to / that to metric | time of ownership, or "to" [?] | low | Acronym likely misrecognized; the correct form is not certain, so the raw wording is kept and flagged. |
| 01:50 | from to the frontier | from to the frontier [?] | low | Garbled phrase; raw wording kept and flagged. |
